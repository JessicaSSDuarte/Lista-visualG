#Questão 09 – Cinco notas

notas = []

try:
    for i in range(5):
        nota = float(input(f"Digite a nota {i + 1}: "))
        notas.append(nota)

    print("Todas as notas:", notas)
    print("Média:", sum(notas) / len(notas))
    print("Maior nota:", max(notas))
    print("Menor nota:", min(notas))

except ValueError:
    print("Erro: informe apenas números.")
