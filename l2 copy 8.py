livros = [
    [1, "Dom Casmurro", "Machado de Assis", 1899],
    [2, "O Cortiço", "Aluísio Azevedo", 1890],
    [3, "Iracema", "José de Alencar", 1865]
]

titulo_procurado = "O Cortiço"

for livro in livros:
    if livro[1] == titulo_procurado:
        print("Livro localizado!")
        break


