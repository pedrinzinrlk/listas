# Lista de produtos: [ID, nome, preço]
produtos = [
    [1, "Notebook", 3500.0],
    [2, "Mouse", 80.0],
    [3, "Teclado", 150.0]
]

print("Produtos:")
for produto in produtos:
    print(f"ID: {produto[0]} - Nome: {produto[1]} - Preço: R$ {produto[2]:.2f}")

id_procurado = 2
produto_encontrado = None

for produto in produtos:
    if produto[0] == id_procurado:
        produto_encontrado = produto
        break

if produto_encontrado:
    print(f"\nProduto localizado (ID {id_procurado}): {produto_encontrado}")
else:
    print(f"\nProduto com ID {id_procurado} não encontrado.")

id_remover = 2

for produto in produtos:
    if produto[0] == id_remover:
        produtos.remove(produto)
        print(f"\nProduto com ID {id_remover} removido.")
        break
else:
    print(f"\nProduto com ID {id_remover} não encontrado para remoção.")

print("\nLista após a remoção:")
for produto in produtos:
    print(f"ID: {produto[0]} - Nome: {produto[1]} - Preço: R$ {produto[2]:.2f}")


