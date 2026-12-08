#Questão 21 – Carga horária de estudos


disciplinas = [
    "Programação",
    "Banco de Dados",
    "Redes de Computadores"
]

total = 0

for disciplina in disciplinas:
    horas = float(input(f"Digite as horas de estudo para {disciplina}: "))

    if horas < 0:
        print("Valor inválido!")
    else:
        total += horas

print("Carga horária total:", total, "horas")
