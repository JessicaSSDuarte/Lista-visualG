#Q1

Horas = int(input("Digite a quantidade de Horas: " ))
Minutos = int(input("Digite a quantidade de Minutos: "))
Segundos = (Horas* 3600) + (Minutos*60)
print(f"Tempo total em segundos: {Segundos}s")

#Q2

Tempo = float(input("Digite o tempo de deslocamento em horas: "))

Segundos = (Tempo*3600) # 30km/s = 30000m/s
Distancia = (30000*Segundos) #30km/s = 30000m/s
print(f"Distancia total percorrida: ",Distancia, "Metros")

#Q3

N = float(input("Digite o valor de N: "))
X = float(input("Digite o valor de X: "))

Resultado = N ** X

print(f"Resultado: ", Resultado)

#Q4

import math

print("1 - Hipotenusa")
print("2 - Cateto")

opcao = int(input("Escolha uma opção: "))

if opcao == 1:
    cateto1  = float(input("Digite o primeiro cateto: "))
    cateto2 = float(input("Digite o segundo cateto: "))

    hipotenusa = math.sqrt(cateto1**2 + cateto2**2)
    print("Hipotenusa =", hipotenusa)

elif opcao == 2:
    hipotenusa = float(input("Digite a hipotenusa: "))
    cateto =float(input("Digite o cateto: "))

    Resultado = math.sqrt(hipotenusa**2 - cateto**2)

    print("Cateto =", Resultado)

else:
    print("Opção inválida.")

#Q5

Final_placa = int(input("Digite o último número da placa: "))

if Final_placa %2 == 0:
    print("Diriga-se o seu veículo com final par ao Portão A")
else:
    print("Diriga-se o seu veículo com final impar ao Portão B")

#Q6

import math

Valor=  2**0.5
Raiz = math.sqrt( 2**0.5)

#Q7

arquivos = 5776

if arquivos % 3 == 0:
    print("Os arquivos podem ser distribuídos igualmente.")
else:
    print("Os arquivos não podem ser distribuídos igualmente.")

#Q8

Projeto = input("Digite o nome do Projeto: ")
Orientador = input("Digite o nome do orientador: ")

print("O Projeto", Projeto, "é orientado por", Orientador + ".")

#Q9

L1 = float(input("Digite o lado L1: "))
L2 = float(input("Digite o lado L2: "))
L3 = float(input("Digite o lado L3: "))

if L1 + L2 > L3 and L1 + L3 > L2 and L2 + L3 > L1:
    print("Os valores formam um triângulo.")

    if L1 == L2 and L2 == L3:
        print("O triângulo é equilátero.")
    elif L1 != L2 and L1 != L3 and L2 != L3:
        print("O triângulo é escaleno.")
    else:
        print("O triângulo é isósceles.")
else:
    print("Os valores não formam um triângulo.")

#Q10

valor = float(input("Digite o valor financiado: "))
taxa = float(input("Digite a taxa de juros mensal (%): "))
meses = int(input("Digite a quantidade de meses: "))

juros = valor * (taxa / 100) * meses
montante = valor + juros

print("Juros acumulados: R$", juros)
print("Montante total a pagar: R$", montante)

#Q11

valor = float(input("Digite o valor do empréstimo: "))
taxa = float(input("Digite a taxa de juros mensal (%): "))
meses = int(input("Digite a quantidade de meses: "))

juros = valor * (taxa / 100) * meses
montante = valor + juros

print("Juros pagos: R$", juros)
print("Montante total: R$", montante)

#Q12

setor1 = int(input("Quantidade do setor 1: "))
setor2 = int(input("Quantidade do setor 2: "))
setor3 = int(input("Quantidade do setor 3: "))
setor4 = int(input("Quantidade do setor 4: "))

total = setor1 + setor2 + setor3 + setor4

print("Total de produtos recebidos:", total)

#Q13

temp1 = float(input("Digite a primeira temperatura: "))
temp2 = float(input("Digite a segunda temperatura: "))
temp3 = float(input("Digite a terceira temperatura: "))

media = (temp1 + temp2 + temp3) / 3

print("Temperatura média:", media)

#Q14

preco = float(input("Digite o preço unitário: "))
quantidade = int(input("Digite a quantidade: "))
desconto = float(input("Digite o desconto em reais: "))

total = (preco * quantidade) - desconto

print("Valor final da compra: R$", total)

#Q15

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 * 4 + nota2 * 6) / 10

print("Média final:", media)

#Q16

V = float(input("Digite a tensão em volts: "))
I = float(input("Digite a corrente em amperes: "))

R = V / I

print("Resistência elétrica:", R, "ohms")

#Q17
V = float(input("Digite a tensão em volts: "))
R = float(input("Digite a resistência em ohms: "))

I = V / R

print("Corrente elétrica:", I, "amperes")

#Q18

V = float(input("Digite a tensão em volts: "))
I = float(input("Digite a corrente em amperes: "))

P = V * I

print("Potência elétrica:", P, "watts")

#Q19

P = float(input("Digite a potência em watts: "))
V = float(input("Digite a tensão em volts: "))

I = P / V

print("Corrente elétrica:", I, "amperes")

#Q20

nome = input("Digite o nome: ")
ano = int(input("Digite o ano de nascimento: "))

idade = 2026 - ano

if idade >= 18:
    situacao = "Acesso permitido normalmente."
else:
    situacao = "Acesso permitido somente acompanhado de um responsável."

print("Nome:", nome)
print("Idade:", idade)
print(situacao)

#Q21

variacao = float(input("Digite a variação de temperatura: "))

diferenca = abs(variacao)

print("Magnitude da diferença:", diferenca, "°C")

#Q22

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

print("Média final:", media)

if media >= 6:
    print("Aprovado")
else:
    print("Reprovado")

#Q23

num1 = float(input("Digite o primeiro valor: "))
num2 = float(input("Digite o segundo valor: "))

operacao = input("Digite a operação (+, -, * ou /): ")

if operacao == "+":
    resultado = num1 + num2
elif operacao == "-":
    resultado = num1 - num2
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "/":
    resultado = num1 / num2
else:
    resultado = "Operação inválida."

print("Resultado:", resultado)

#Q24

v1 = float(input("Digite o primeiro valor: "))
v2 = float(input("Digite o segundo valor: "))
v3 = float(input("Digite o terceiro valor: "))
v4 = float(input("Digite o quarto valor: "))
v5 = float(input("Digite o quinto valor: "))

soma = 0
quantidade = 0

if v1 > 0 and v1 < 1000:
    soma += v1
    quantidade += 1

if v2 > 0 and v2 < 1000:
    soma += v2
    quantidade += 1

if v3 > 0 and v3 < 1000:
    soma += v3
    quantidade += 1

if v4 > 0 and v4 < 1000:
    soma += v4
    quantidade += 1

if v5 > 0 and v5 < 1000:
    soma += v5
    quantidade += 1

if quantidade > 0:
    media = soma / quantidade
    print("Média das medições válidas:", media)
else:
    print("Nenhuma medição válida.")

#Q25

horas = float(input("Digite a quantidade de horas de estudo: "))

if horas < 10:
    print("Quantidade muito baixa.")
elif horas > 40:
    print("Quantidade muito alta.")
else:
    print("Plano configurado com", horas, "horas.")
    
#Q26

idade = int(input("Digite a idade: "))

if idade < 0:
    print("Idade inválida.")
elif idade <= 12:
    print("Criança")
elif idade <= 18:
    print("Adolescente")
else:
    print("Adulto")

#Q27

usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if usuario == "Fesor" and senha == "DOm1No":
    print("Login realizado com sucesso.")
else:
    print("Usuário ou senha inválidos.")

#Q28

x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))

if x > 0 and y > 0:
    print("Primeiro Quadrante")
elif x < 0 and y > 0:
    print("Segundo Quadrante")
elif x < 0 and y < 0:
    print("Terceiro Quadrante")
elif x > 0 and y < 0:
    print("Quarto Quadrante")
else:
    print("O ponto está localizado em um dos eixos ou na origem.")

#Q29

frequencia = float(input("Digite a frequência (%): "))
media = float(input("Digite a média: "))

if frequencia >= 75 and media >= 7:
    print("Acesso autorizado.")
else:
    print("Acesso negado.")

#Q30

ano = int(input("Digite o ano: "))

if ano % 400 == 0:
    print("É bissexto.")
elif ano % 4 == 0 and ano % 100 != 0:
    print("É bissexto.")
else:
    print("Não é bissexto.")

#Q31

ano = int(input("Digite o ano: "))

if ano % 400 == 0:
    print("É bissexto.")
elif ano % 4 == 0 and ano % 100 != 0:
    print("É bissexto.")
else:
    print("Não é bissexto.")

#Q32

peso = float(input("Digite o peso em kg: "))
altura = float(input("Digite a altura em metros: "))

imc = peso / (altura ** 2)

print("IMC:", imc)

if imc < 18.5:
    print("Abaixo do peso, xiii ta ruim")
elif imc < 25:
    print("Peso normal, ta de boa")
elif imc < 30:
    print("Sobrepeso, vamo observar")
else:
    print("Obesidade, ta puxada em!!")