#Questão 10 – Dicionário de estudante

estudante = {
    "nome": "João",
    "matricula": "2026001",
    "idade": 20,
    "curso": "Ciência da Computação",
    "semestre": 2
}

for chave, valor in estudante.items():
    print(chave, ":", valor)
