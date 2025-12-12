const senhaCadastro = document.getElementById('senha');
const confirmaCadastro = document.getElementById('confirmaSenha');
const btnSubmit = document.getElementById('btnSubmit');

if (senhaCadastro && confirmaCadastro) {
    senhaCadastro.addEventListener('input', validaTudo);
    confirmaCadastro.addEventListener('input', validaTudo);
}

function validaTudo() {
    var senha = document.getElementById('senha').value;
    var confirmarSenha = document.getElementById('confirmaSenha').value;

    document.getElementById('minuscula').style.color = 'red';
    document.getElementById('maiuscula').style.color = 'red';
    document.getElementById('numero').style.color = 'red';
    document.getElementById('especial').style.color = 'red';
    document.getElementById('senhasNaoCoincidem').style.color = 'red';
    document.getElementById('senhasNaoCoincidem').innerText = '* Senhas não coincidem';
    document.getElementById('quantidade').style.color = 'red';

    // Atualiza indicadores de força
    for (let i = 0; i < senha.length; i++) {
        const c = senha[i];
        if (c >= 'a' && c <= 'z') {
            document.getElementById('minuscula').style.color = 'green';
        } else if (c >= 'A' && c <= 'Z') {
            document.getElementById('maiuscula').style.color = 'green';
        } else if (c >= '0' && c <= '9') {
            document.getElementById('numero').style.color = 'green';
        } else if ('!@#$%^&*()_+[]{}|:;,.<>?'.includes(c)) {
            document.getElementById('especial').style.color = 'green';
        }
    }

    if (senha.length >= 8) {
        document.getElementById('quantidade').style.color = 'green';
    }

    // Verifica coincidência
    if (senha && senha === confirmarSenha) {
        document.getElementById('senhasNaoCoincidem').style.color = 'green';
        document.getElementById('senhasNaoCoincidem').innerText = '* Senhas coincidem';
    }

    // Habilita botão se todos forem verdes
    if (document.getElementById('minuscula').style.color === 'green') {
        okMinuscula = true;
    }
    if (document.getElementById('maiuscula').style.color === 'green') {
        okMaiuscula = true;
    }
    if (document.getElementById('numero').style.color === 'green') {
        okNumero = true;
    }
    if (document.getElementById('especial').style.color === 'green') {
        okEspecial = true;
    }
    if (document.getElementById('senhasNaoCoincidem').style.color === 'green') {
        okCoincide = true;
    }
    if (document.getElementById('quantidade').style.color === 'green') {
        okQuantidade = true;
    }
    if (okMinuscula && okMaiuscula && okNumero && okEspecial && okCoincide && okQuantidade) {
        btnSubmit.disabled = false;
    } else {
        btnSubmit.disabled = true;
    }
}

function validaEspaco() {
    if (document.getElementById('nome')) {
        valorInput = document.getElementById('nome')
    } else if (document.getElementById('descricao')) {
        valorInput = document.getElementById('descricao')
    } else if ()

        if (valorInput.value.startsWith(' ')) {
        valorInput.value = valorInput.value.trimStart();
    }
};