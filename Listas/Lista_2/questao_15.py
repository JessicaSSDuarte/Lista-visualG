#Questão 15 – Informações de uma disciplina

disciplina = {
    "nome": "Programação",
    "professor": "Carlos",
    "carga_horaria": 60,
    "quantidade_alunos": 30,
    "situacao": "Ativa"
}

for chave, valor in disciplina.items():
    print(chave, ":", valor)
