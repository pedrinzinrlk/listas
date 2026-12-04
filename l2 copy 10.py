livros = [
    [1, "Dom Casmurro", "Machado de Assis", 1899],
    [2, "O Cortiço", "Aluísio Azevedo", 1890],
    [3, "Iracema", "José de Alencar", 1865]
]

id_remover = 2

for indice, livro in enumerate(livros):
    if livro[0] == id_remover:
        livros.pop(indice)
        break

print(livros)


