from src.validador import validar_senha

def main():
    senha = input("Digite a senha que deseja validar: ")
    erros = validar_senha(senha)
    
    if erros:
        print("\nErros encontrados:")
        for e in erros:
            print(f"- {e}")
    else:
        print("Senha válida!")

if __name__ == "__main__":
    main()
