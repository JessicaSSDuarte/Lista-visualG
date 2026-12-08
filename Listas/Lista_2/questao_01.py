#Questão 01 – Números divisíveis por 6
soma = 0
quantidade = 0

while quantidade < 10:
    numero = int(input("Digite um número divisível por 6: "))

    if numero % 6 == 0:
        soma += numero
        quantidade += 1
        print("Número aceito!")
    else:
        print("Número inválido! Digite outro.")

print("Soma dos números:", soma)
