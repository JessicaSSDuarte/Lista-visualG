#Questão 27 – Contagem de letras em arquivo

contagem = {}

with open("texto.txt", "r", encoding="utf-8") as arquivo:
    texto = arquivo.read().lower()

for letra in texto:
    if letra.isalpha():
        if letra in contagem:
            contagem[letra] += 1
        else:
            contagem[letra] = 1

for letra, quantidade in sorted(contagem.items()):
    print(letra, ":", quantidade)
