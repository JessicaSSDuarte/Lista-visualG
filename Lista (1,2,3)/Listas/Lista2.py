#Questão 01 – Números divisíveis por 6
soma = 0
quantidade = 0

while quantidade < 10:
    numero = int(input("Digite um número divisível por 6: "))

    if numero % 6 == 0:
        soma += numero
        quantidade += 1
        print("Número aceito!")
    else:
        print("Número inválido! Digite outro.")

print("Soma dos números:", soma)

#Questão 02 – Criar listas

# a) Números de 1 a 10
numeros = list(range(1, 11))

# b) Quatro disciplinas
disciplinas = [
    "Programação",
    "Banco de Dados",
    "Redes de Computadores",
    "Engenharia de Software"
]

# c) Ano de ingresso e ano atual
anos = [2024, 2026]

print(numeros)
print(disciplinas)
print(anos)

#Questão 03 – Linguagens de programação

linguagens = ["Python", "Java", "JavaScript", "C", "PHP"]

for linguagem in linguagens:
    print(linguagem)

#Questão 04 – Soma dos números ímpares de 1 a 10
soma = 0

for numero in range(1, 11):
    if numero % 2 != 0:
        soma += numero

print("Soma dos números ímpares:", soma)

#Questão 05 – Ordem decrescente

for numero in range(10, 0, -1):
    print(numero)

#Questão 06 – Tabuada

numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

#Questão 07 – Média com try/except

notas = []

try:
    quantidade = int(input("Quantas notas deseja informar? "))

    for i in range(quantidade):
        nota = float(input(f"Digite a nota {i + 1}: "))
        notas.append(nota)

    media = sum(notas) / len(notas)
    print("Média:", media)

except ZeroDivisionError:
    print("Erro: a lista de notas está vazia.")

except ValueError:
    print("Erro: digite apenas números.")

#Questão 08 – Alunos aprovados

notas = [8.0, 7.5, 6.0, 9.0, 5.5, 7.0, 8.5, 4.0, 10.0, 6.5]

aprovados = 0

for nota in notas:
    if nota >= 7.0:
        aprovados += 1

print("Quantidade de alunos aprovados:", aprovados)



#Questão 09 – Cinco notas

notas = []

try:
    for i in range(5):
        nota = float(input(f"Digite a nota {i + 1}: "))
        notas.append(nota)

    print("Todas as notas:", notas)
    print("Média:", sum(notas) / len(notas))
    print("Maior nota:", max(notas))
    print("Menor nota:", min(notas))

except ValueError:
    print("Erro: informe apenas números.")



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


#Questão 12 – Números e seus quadrados

quadrados = {}

for numero in range(1, 11):
    quadrados[numero] = numero ** 2

for chave, valor in quadrados.items():
    print(chave, ":", valor)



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


#Questão 14 – Contar palavras

frase = input("Digite uma frase: ")

palavras = frase.split()
contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

for palavra, quantidade in contagem.items():
    print(palavra, ":", quantidade)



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


#Questão 16 – Dicionário de estudantes e notas


estudantes = {
    "João": 8.0,
    "Maria": 9.0,
    "Pedro": 6.5
}

for nome, nota in estudantes.items():
    print("Aluno:", nome)
    print("Nota final:", nota)

    if nota >= 7.0:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")

    print("-------------------")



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



#Questão 18 – Inventário de equipamentos


equipamento = {
    "equipamento": "Computador",
    "marca": "Dell",
    "situacao": "Funcionando"
}

for chave, valor in equipamento.items():
    print(chave, ":", valor)



#Questão 19 – Boletim escolar


alunos = {
    "João": {
        "Nota 1": 8.0,
        "Nota 2": 7.5
    },
    "Maria": {
        "Nota 1": 9.0,
        "Nota 2": 8.5
    }
}

for nome, notas in alunos.items():
    media = (notas["Nota 1"] + notas["Nota 2"]) / 2

    print("Aluno:", nome)
    print("Nota 1:", notas["Nota 1"])
    print("Nota 2:", notas["Nota 2"])
    print("Média:", media)

    if media >= 7.0:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")

    print("-------------------")


#Questão 20 – Sistema de Gerenciamento Acadêmico


def exibir_nome_do_programa():
    """Exibe o nome do sistema."""
    print("SISTEMA DE GERENCIAMENTO ACADÊMICO")


def exibir_menu():
    """Exibe as opções disponíveis."""
    print("\n1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Alterar situação")
    print("0 - Sair")


def cadastrar_estudante():
    """Exibe a opção de cadastro."""
    print("Opção Cadastrar estudante selecionada.")


def listar_estudantes():
    """Exibe a opção de listagem."""
    print("Opção Listar estudantes selecionada.")


def alterar_situacao_estudante():
    """Exibe a opção de alteração."""
    print("Opção Alterar situação selecionada.")


def opcao_invalida():
    """Informa que a opção é inválida."""
    print("A opção escolhida não existe.")


def finalizar_programa():
    """Encerra o sistema."""
    print("O sistema está sendo encerrado.")


def main():
    """Coordena a execução do programa."""
    exibir_nome_do_programa()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_estudante()
        elif opcao == "2":
            listar_estudantes()
        elif opcao == "3":
            alterar_situacao_estudante()
        elif opcao == "0":
            finalizar_programa()
            break
        else:
            opcao_invalida()


main()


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



#Questão 22 – Cadastro de estudante


def cadastrar_estudante():
    """Cadastra os dados de um estudante."""

    nome = input("Nome do estudante: ")
    matricula = input("Matrícula: ")
    curso = input("Curso: ")

    print("\nCadastro realizado com sucesso!")
    print("Nome:", nome)
    print("Matrícula:", matricula)
    print("Curso:", curso)


cadastrar_estudante()


#Questão 23 – Comparação de matrículas

curso1 = int(input("Quantidade de alunos do Curso 1: "))
curso2 = int(input("Quantidade de alunos do Curso 2: "))

if curso1 > curso2:
    resultado = "O Curso 1 possui mais alunos."
elif curso2 > curso1:
    resultado = "O Curso 2 possui mais alunos."
else:
    resultado = "Os dois cursos possuem a mesma quantidade de alunos."

print(resultado)

with open("resultado.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(resultado)

    arquivo.write(f"\nCurso 1: {curso1} alunos")
    arquivo.write(f"\nCurso 2: {curso2} alunos")

print("Dados salvos no arquivo resultado.txt")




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



#Questão 25 – Filtrar tempos de resposta


def filtrar_tempos(tempos, limite_inferior, limite_superior):
    """Filtra os tempos dentro dos limites informados."""

    resultado = []

    for tempo in tempos:
        if limite_inferior <= tempo <= limite_superior:
            resultado.append(tempo)

    print("Tempos filtrados:", resultado)


tempos = [15, 22, 35, 48, 60, 75, 90, 120]

limite_inferior = 35
limite_superior = 75

filtrar_tempos(tempos, limite_inferior, limite_superior)


#Questão 26 – Cálculo de comissão

def calcular_comissao(valor):
    """Calcula a comissão de 10% sobre um serviço."""
    comissao = valor * 0.10
    return comissao


valor = float(input("Digite o valor do serviço: "))

comissao = calcular_comissao(valor)

print("Comissão do técnico: R$", comissao)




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
