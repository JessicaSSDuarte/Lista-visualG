#Questão 08 – Alunos aprovados

notas = [8.0, 7.5, 6.0, 9.0, 5.5, 7.0, 8.5, 4.0, 10.0, 6.5]

aprovados = 0

for nota in notas:
    if nota >= 7.0:
        aprovados += 1

print("Quantidade de alunos aprovados:", aprovados)
