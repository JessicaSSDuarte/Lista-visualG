#Questão 17 – Agenda telefônica

agenda = {}

for i in range(3):
    nome = input("Digite o nome: ")
    telefone = input("Digite o telefone: ")
    agenda[nome] = telefone

busca = input("Digite o nome para procurar: ")

if busca in agenda:
    print("Telefone:", agenda[busca])
else:
    print("Contato não encontrado.")
