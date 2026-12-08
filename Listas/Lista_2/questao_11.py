#Questão 11 – Atualizar dicionário

estudante = {
    "nome": "João",
    "matricula": "2026001",
    "idade": 20,
    "curso": "Ciência da Computação",
    "semestre": 2
}

estudante["semestre"] = 3
estudante["email"] = "joao@instituicao.edu.br"
del estudante["idade"]

print(estudante)
