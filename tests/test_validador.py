import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.validador import validar_senha

def test_senha_valida():
    assert validar_senha("Senha123!") == []

def test_senha_curta():
    assert "A senha deve ter pelo menos 8 caracteres." in validar_senha("Ab1@")

def test_sem_maiuscula():
    assert "A senha deve conter pelo menos uma letra maiúscula." in validar_senha("senha123!")

def test_sem_minuscula():
    assert "A senha deve conter pelo menos uma letra minúscula." in validar_senha("SENHA123!")

def test_sem_numero():
    assert "A senha deve conter pelo menos um número." in validar_senha("Senha@@@")

def test_sem_caractere_especial():
    assert "A senha deve conter pelo menos um caractere especial (@, #, $, %, !, &, *)." in validar_senha("Senha123")
