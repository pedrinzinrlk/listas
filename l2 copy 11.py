funcionarios = []

funcionarios.append([1, "Ana Silva", "Desenvolvedora", 5000.0])
funcionarios.append([2, "Carlos Souza", "Analista", 4200.0])

for funcionario in funcionarios:
    print(f"ID: {funcionario[0]} | Nome: {funcionario[1]} | Cargo: {funcionario[2]} | Salário: R$ {funcionario[3]:.2f}")


