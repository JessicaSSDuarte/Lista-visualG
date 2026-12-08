# QUESTÃO 17
def q17():
    texto = input("Digite dez letras (sem espaços): ")
    while len(texto) != 10 or not texto.isalpha():
        texto = input("Digite exatamente dez letras, sem espaços: ")
    vogais = sum(1 for c in texto.lower() if c in "aeiouáéíóúâêôãõ")
    consoantes = 10 - vogais
    print("Quantidade de vogais:", vogais)
    print("Quantidade de consoantes:", consoantes)
