from flask import Flask, render_template, request, flash, redirect, send_file, url_for, session, send_from_directory
from datetime import datetime, date, timedelta
import fdb

app = Flask(__name__)

host = 'localhost'
database = r'C:\Users\Aluno\Desktop\farmaciaFDA\BANCO.FDB'
user = 'sysdba'
password = 'masterkey'

app.secret_key = 'farmacia'

con = fdb.connect(host=host, database=database, user=user, password=password)

@app.route('/')
def index():
    usuario_logado = session.get('usuario_logado', False)
    return render_template('index.html', usuario_logado=usuario_logado)

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    usuario_logado = session.get('usuario_logado', False)
    if usuario_logado:
        flash('Você já está logado.', 'erro')
        return redirect(url_for('index'))
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        cpf = request.form['cpf']
        senha = request.form['senha']

        cursor = con.cursor()
        try:
            cursor.execute("SELECT 1 FROM USUARIOS WHERE CPF = ?", (cpf,))
            if cursor.fetchone():
                flash('CPF já cadastrado.', 'erro')
                return render_template('cadastro.html')
            else:
                cursor.execute("INSERT INTO USUARIOS (NOME, EMAIL, CPF, SENHA, TIPO) VALUES (?, ?, ?, ?, 0)", (nome, email, cpf, senha, ))
                con.commit()
        finally:    
            cursor.close()
        session['nome'] = nome
        session['email'] = email
        session['cpf'] = cpf


        flash('Cadastro realizado com sucesso!', 'sucesso')
        return redirect(url_for('login'))
    return render_template('cadastro.html', usuario_logado=usuario_logado)

@app.route('/login', methods=['GET', 'POST'])
def login():
    usuario_logado = session.get('usuario_logado', False)
    if usuario_logado:
        flash('Você já está logado.', 'erro')
        return redirect(url_for('medicamentos'))
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        cursor = con.cursor()
        try:
            cursor.execute("SELECT NOME, CPF, TIPO FROM USUARIOS WHERE EMAIL = ? AND SENHA = ?", (email, senha))
            user = cursor.fetchone()
            if user:
                session['usuario_logado'] = True
                session['nome'] = user[0]
                session['cpf'] = user[1]
                session['email'] = email
                session['tipo'] = user[2]

                flash('Login realizado com sucesso!', 'sucesso')
                if user[2] == 1:
                    return redirect(url_for('dashboard_adm'))
                else:
                    return redirect(url_for('medicamentos'))
            else:
                flash('CPF ou senha incorretos.', 'erro')
        finally:
            cursor.close()
    return render_template('login.html', usuario_logado=usuario_logado)

@app.route('/dashboard_adm')
def dashboard_adm():
    if not session.get('usuario_logado') or session.get('tipo') != 1:
        flash('Acesso negado. Área restrita para administradores.', 'erro')
        return redirect(url_for('login'))    
    usuario_logado = session.get('usuario_logado', False)
    try:
        cursor = con.cursor()
        cursor.execute("SELECT NOME, EMAIL, CPF FROM USUARIOS WHERE TIPO = 0")
        usuarios = cursor.fetchall()
        # selecionar medicamentos
        cursor.execute("SELECT NOME, CATEGORIA, VALOR, ESTOQUE FROM MEDICAMENTOS")
        medicamentos = cursor.fetchall()
    finally:
        cursor.close()
    return render_template('dashadm.html', usuario_logado=usuario_logado, usuarios=usuarios, medicamentos=medicamentos)

@app.route('/medicamentos')
def medicamentos():
    usuario_logado = session.get('usuario_logado', False)
    if not usuario_logado:
        flash('Você precisa estar logado para acessar os medicamentos.', 'erro')
        return redirect(url_for('login'))
    cursor = con.cursor()
    try:
        cursor.execute("SELECT NOME, CATEGORIA, VALOR, ESTOQUE FROM MEDICAMENTOS")
        medicamentos = cursor.fetchall()
    finally:
        cursor.close()
    return render_template('medicamentos.html', usuario_logado=usuario_logado, medicamentos=medicamentos)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logout realizado com sucesso!', 'sucesso')
    return redirect(url_for('index'))

@app.route('/adicionar_medicamentos', methods=['POST','GET'])
def adicionar_medicamentos():
    usuario_logado = session.get('usuario_logado', False)
    if not session.get('usuario_logado') or session.get('tipo') != 1:
        flash('Acesso negado. Área restrita para administradores.', 'erro')
        return redirect(url_for('login'))    
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        categoria = request.form['categoria']
        valor = request.form['valor']
        estoque = request.form['estoque']

        cursor = con.cursor()
        try:
            cursor.execute("INSERT INTO MEDICAMENTOS (NOME, DESCRICAO, CATEGORIA, VALOR, ESTOQUE) VALUES (?, ?, ?, ?, ?)", (nome, descricao, categoria, valor, estoque))
            con.commit()
            flash('Medicamento adicionado com sucesso!', 'sucesso')
        finally:
            cursor.close()
    return render_template('adicionar_medicamentos.html', usuario_logado=usuario_logado)

if __name__ == '__main__':
    app.run(debug=True)