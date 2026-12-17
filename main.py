lista_livros = []

def cadastrar_livos():
    print("\n--- Cadastrar Livro ---")

    nome = input("Nome do livro: ")
    editora = input("Nome da editora: ")

    livro = {
        "Nome": nome,
        "Editora": editora
    }

    lista_livros.append(livro.copy())

    print("\n--- Livros Cadastrados ---")

def listar_livros():
    print("\n--- Livros Cadastrados ---")

    if len(lista_livros) == 0:
        print("Nenhum livro cadastrado.")
    else:
        for livro in lista_livros:
            print("Nome:", livro["Nome"])
            print("Editora", livro["Editora"])
            print("-------------------")   

while True:
    print("\n===== Sistema de Livros =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("0 - Sair")

    opcao = input("Escolha uma opção:")

    if opcao == "1":
        cadastrar_livos()
    elif opcao == "2":
        listar_livros()
    elif opcao == "0":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida")

