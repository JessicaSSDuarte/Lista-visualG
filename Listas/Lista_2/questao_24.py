#Questão 24 – Lista de convidados


convidados = []

for i in range(5):
    nome = input("Digite o nome do convidado: ")
    convidados.append(nome)

print("\nConvites:")
for nome in convidados:
    print("Você está convidado para o jantar,", nome)

# Substituir um convidado
convidados[0] = input("\nDigite o nome do novo convidado: ")

# Adicionar três convidados
convidados.insert(0, input("Novo convidado para o início: "))
convidados.insert(len(convidados) // 2, input("Novo convidado para o meio: "))
convidados.append(input("Novo convidado para o final: "))

print("\nLista atualizada:", convidados)

# Manter somente dois convidados
while len(convidados) > 2:
    removido = convidados.pop()
    print(removido, "infelizmente não poderá participar.")

print("\nConvites confirmados:")
for nome in convidados:
    print("Presença confirmada para", nome)

# Esvaziar a lista
convidados.clear()

print("Lista final:", convidados)
