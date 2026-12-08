#Questão 13 – Verificar chave no dicionário

disciplina = {
    "nome": "Programação",
    "professor": "Carlos",
    "carga_horaria": 60,
    "periodo": 1
}

chave = input("Digite o nome de uma chave: ")

if chave in disciplina:
    print("A chave existe.")
else:
    print("A chave não foi encontrada.")
