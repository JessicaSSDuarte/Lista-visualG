#Questão 07 – Média com try/except

notas = []

try:
    quantidade = int(input("Quantas notas deseja informar? "))

    for i in range(quantidade):
        nota = float(input(f"Digite a nota {i + 1}: "))
        notas.append(nota)

    media = sum(notas) / len(notas)
    print("Média:", media)

except ZeroDivisionError:
    print("Erro: a lista de notas está vazia.")

except ValueError:
    print("Erro: digite apenas números.")
