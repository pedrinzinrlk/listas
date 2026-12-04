livros = [
    [1, "Dom Casmurro", "Machado de Assis", 1899],
    [2, "O Cortiço", "Aluísio Azevedo", 1890],
    [3, "Iracema", "José de Alencar", 1865]
]

for livro in livros:
    id_livro = livro[0]
    titulo = livro[1]
    autor = livro[2]
    ano = livro[3]

    print(f'ID: {id_livro} | O livro "{titulo}" foi escrito por {autor} em {ano}.')


