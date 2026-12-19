livros = [
    {"nome": "Dom Casmurro", "editora": "Ática"},
    {"nome": "O Hobbit", "editora": "HarperCollins"},
    {"nome": "1984", "editora": "Companhia das Letras"}
]

pesquisa = input("Digite o nome do livro: ")

encontrado = False

for livro in livros:
    print("\n Livro encontrado")
    print("Nome",livro["nome"])
    print("Editora:", livro["editora"])

    Encontrado = True

if Encontrado == False:
    print("Livro não encontrado")

# A começa como False e muda para True quando o if encontra o livro.
# A verificação final fica fora do for porque é preciso esperar
# a repetição terminar para ter certeza de que nenhum livro corresponde à pesquisa.