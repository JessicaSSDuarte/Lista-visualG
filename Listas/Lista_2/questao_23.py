#Questão 23 – Comparação de matrículas

curso1 = int(input("Quantidade de alunos do Curso 1: "))
curso2 = int(input("Quantidade de alunos do Curso 2: "))

if curso1 > curso2:
    resultado = "O Curso 1 possui mais alunos."
elif curso2 > curso1:
    resultado = "O Curso 2 possui mais alunos."
else:
    resultado = "Os dois cursos possuem a mesma quantidade de alunos."

print(resultado)

with open("resultado.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(resultado)

    arquivo.write(f"\nCurso 1: {curso1} alunos")
    arquivo.write(f"\nCurso 2: {curso2} alunos")

print("Dados salvos no arquivo resultado.txt")
