funcionarios = [
    [1, "Ana Silva", "Desenvolvedora", 5000.0],
    [2, "Carlos Souza", "Analista", 4200.0]
]

id_procurado = 2

for funcionario in funcionarios:
    if funcionario[0] == id_procurado:
        funcionario[3] += 500
        print(f"Salário do funcionário {funcionario[1]} atualizado para R$ {funcionario[3]:.2f}")
        break


