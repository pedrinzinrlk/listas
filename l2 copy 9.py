livros = [
    [1, "Dom Casmurro", "Machado de Assis", 1899],
    [2, "O Cortiço", "Aluísio Azevedo", 1890],
    [3, "Iracema", "José de Alencar", 1865]
]

id_procurado = 99
livro_encontrado = False

for livro in livros:
    if livro[0] == id_procurado:
        print("Livro localizado!")
        livro_encontrado = True
        break

if not livro_encontrado:
    print("Livro não encontrado")


