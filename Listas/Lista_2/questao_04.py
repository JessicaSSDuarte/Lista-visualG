#Questão 04 – Soma dos números ímpares de 1 a 10
soma = 0

for numero in range(1, 11):
    if numero % 2 != 0:
        soma += numero

print("Soma dos números ímpares:", soma)
