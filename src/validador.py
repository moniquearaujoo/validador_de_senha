import re

def validar_tamanho(senha):
    if len(senha) < 8:
        return "A senha deve ter pelo menos 8 caracteres."
    return None

def validar_maiuscula(senha):
    if not re.search(r"[A-Z]", senha):
        return "A senha deve conter pelo menos uma letra maiúscula."
    return None

def validar_minuscula(senha):
    if not re.search(r"[a-z]", senha):
        return "A senha deve conter pelo menos uma letra minúscula."
    return None

def validar_numero(senha):
    if not re.search(r"[0-9]", senha):
        return "A senha deve conter pelo menos um número."
    return None

def validar_caractere_especial(senha):
    if not re.search(r"[@#$%!&*]", senha):
        return "A senha deve conter pelo menos um caractere especial (@, #, $, %, !, &, *)."
    return None

def validar_senha(senha):
    """Função principal que chama todas as validações e retorna lista de erros"""
    erros = []
    for func in [
        validar_tamanho,
        validar_maiuscula,
        validar_minuscula,
        validar_numero,
        validar_caractere_especial
    ]:
        resultado = func(senha)
        if resultado:
            erros.append(resultado)
    return erros
