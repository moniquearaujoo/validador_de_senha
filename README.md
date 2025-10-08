# Validador de Senha

## Descrição do Projeto
Este projeto valida senhas de acordo com regras definidas para garantir segurança básica, verificando tamanho, letras maiúsculas/minúsculas, números e caracteres especiais.

## Estrutura do Projeto
- `src/validador.py`: Funções de validação.
- `tests/test_validador.py`: Testes unitários.
- `main.py`: Aplicação interativa para validar senhas.
- `requirements.txt`: Dependências do projeto.

## Regras de Negócio Testadas
1. A senha deve ter **pelo menos 8 caracteres**.
2. A senha deve conter **pelo menos uma letra maiúscula**.
3. A senha deve conter **pelo menos uma letra minúscula**.
4. A senha deve conter **pelo menos um número**.
5. A senha deve conter **pelo menos um caractere especial** (`@`, `#`, `$`, `%`, `!`, `&`, `*`).

## Como Executar a Aplicação
1. Crie e ative o ambiente virtual:

```bash
python -m venv venv
source venv/Scripts/activate  # Windows (Git Bash)
# ou
source venv/bin/activate      # Linux/Mac
