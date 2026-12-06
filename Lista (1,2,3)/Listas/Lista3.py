#LISTA 03 - ESTRUTURAS DE DADOS, ARQUIVOS, MODULARIZACAO E POO


# QUESTÃO 01
import csv
import json

from lista_python_vscode.main import BASE, ler_float, ler_int


def q01():
    anterior = 0
    for ciclo in range(10):
        print(f"Ciclo: {ciclo} | Anterior: {anterior} | Soma: {ciclo + anterior}")
        anterior = ciclo


# QUESTÃO 02
def q02():
    a = ler_int("Primeiro valor: ")
    b = ler_int("Segundo valor: ")
    resultado = a + b
    print("Resultado:", 1000 if resultado >= 1000 else resultado)


# QUESTÃO 03
def q03():
    latencias = []
    for i in range(10):
        latencias.append(ler_float(f"Latência do teste {i+1} (ms): "))
    adequados = [x for x in latencias if x <= 100]
    altos = [x for x in latencias if x > 100]
    print("Testes com latência <= 100 ms:", len(adequados))
    print("Testes com latência > 100 ms:", len(altos))
    print(f"Média das latências: {sum(latencias)/len(latencias):.2f} ms")
    print(f"Maior latência: {max(latencias):.2f} ms")


# QUESTÃO 04
def q04():
    softwares = [input(f"Nome do software {i+1}: ") for i in range(5)]
    print("Lista original:", softwares)
    novo = input("Nome do novo software: ")
    softwares.append(novo)
    removido = softwares.pop(1)
    print("Software removido:", removido)
    print("Lista após as alterações:", softwares)


# QUESTÃO 05

def q05():
    portas = [n for n in range(201) if n % 5 == 0]
    print("Portas multiplas de 5 em ordem decrescente:")
    print(*sorted(portas, reverse=True), sep=", ")


# QUESTÃO 06
def q06():
    codigos = input("Informe os códigos do primeiro grupo separados por espaço: ").split()
    codigos2 = input("Informe os códigos do segundo grupo separados por espaço: ").split()
    conjunto1, conjunto2 = set(codigos), set(codigos2)
    comuns = sorted(conjunto1 & conjunto2)
    print("Identificadores presentes nos dois grupos:", comuns)


# QUESTÃO 07
def q07():
    limite = ler_int("Informe um número inteiro positivo: ")
    if limite < 1:
        print("Informe um número maior que zero.")
        return
    for n in range(1, limite + 1):
        print(str(n) * n)


# QUESTÃO 08
def q08():
    n = ler_int("Número inteiro para a tabuada: ")
    print(f"Tabuada do {n}:")
    for i in range(1, 11):
        print(f"{n} x {i:2} = {n*i}")


# QUESTÃO 09
def q09():
    inicio = ler_int("Primeiro número do intervalo: ")
    fim = ler_int("Último número do intervalo: ")
    if inicio > fim:
        inicio, fim = fim, inicio
    valores = list(range(inicio, fim + 1))
    print("Média dos números do intervalo:", sum(valores) / len(valores))


# QUESTÃO 10
def q10():
    medidas = [ler_float(f"Latência da medição {i+1} (ms): ") for i in range(10)]
    print(f"Menor latência registrada: {min(medidas):.2f} ms")


# QUESTÃO 11
def q11():
    valores = [ler_int(f"Valor do período {i+1}: ") for i in range(15)]
    print("Maior valor observado:", max(valores))
    print("Soma dos valores:", sum(valores))


# QUESTÃO 12
def q12():
    valores = [ler_int(f"Código {i+1}: ") for i in range(10)]
    divisiveis = [n for n in valores if n % 3 == 0]
    print("Números divisíveis por 3:", divisiveis)


# QUESTÃO 13
def q13():
    while True:
        c = ler_float("Temperatura em Celsius: ")
        print("Fahrenheit:", (c * 9/5) + 32)
        print("Kelvin:", c + 273.15)
        opcao = input("Deseja fazer outra conversão? (s/n): ").strip().lower()
        if opcao != "s":
            break


# QUESTÃO 14
def q14():
    n = ler_int("Número inteiro não negativo: ")
    if n < 0:
        print("Não é possível calcular o fatorial de número negativo.")
        return
    fatorial = 1
    for i in range(2, n + 1):
        fatorial *= i
    print(f"{n}! = {fatorial}")


# QUESTÃO 15
def q15():
    valores = [ler_int(f"Identificador {i+1} (de 1 a 20): ") for i in range(10)]
    selecionados = [n for n in valores if 0 < n < 20 and n % 2 == 0]
    print("Identificadores pares, maiores que zero e menores que 20:", selecionados)
    if selecionados:
        print("Média:", sum(selecionados) / len(selecionados))
    else:
        print("Nenhum identificador atende aos critérios.")


# QUESTÃO 16
def q16():
    inicio = ler_int("Limite inicial do intervalo: ")
    fim = ler_int("Limite final do intervalo: ")
    if inicio > fim:
        inicio, fim = fim, inicio
    valores = [n for n in range(inicio, fim + 1) if n % 7 == 0]
    print("Códigos múltiplos de 7:", valores)
    print("Quantidade:", len(valores))


# QUESTÃO 17
def q17():
    texto = input("Digite dez letras (sem espaços): ")
    while len(texto) != 10 or not texto.isalpha():
        texto = input("Digite exatamente dez letras, sem espaços: ")
    vogais = sum(1 for c in texto.lower() if c in "aeiouáéíóúâêôãõ")
    consoantes = 10 - vogais
    print("Quantidade de vogais:", vogais)
    print("Quantidade de consoantes:", consoantes)


# QUESTÃO 18
def q18():
    equipamentos = []
    for i in range(5):
        nome = input(f"Nome do equipamento {i+1}: ")
        preco = ler_float("Preço: R$ ")
        equipamentos.append({"nome": nome, "preco": preco})
    equipamentos.sort(key=lambda x: x["preco"], reverse=True)
    print("Equipamentos do mais caro para o mais barato:")
    for item in equipamentos:
        print(f'{item["nome"]}: R$ {item["preco"]:.2f}')


# QUESTÃO 19
def q19():
    valores = [ler_int(f"Uso da CPU no instante {i+1}: ") for i in range(7)]
    print("Valores na ordem inversa:", list(reversed(valores)))


# QUESTÃO 20
def q20():
    medidas = [ler_float(f"Memória utilizada no teste {i+1}: ") for i in range(5)]
    print("Soma das cinco medições:", sum(medidas))


# QUESTÃO 21
def q21():
    alternativas = "ABCDE"
    gabarito = []
    respostas = []
    print("Informe as 25 respostas do gabarito (A, B, C, D ou E).")
    for i in range(25):
        r = input(f"Gabarito {i+1}: ").strip().upper()
        while r not in alternativas:
            r = input("Use apenas A, B, C, D ou E: ").strip().upper()
        gabarito.append(r)
    print("Agora informe as respostas do estudante.")
    for i in range(25):
        r = input(f"Resposta {i+1}: ").strip().upper()
        while r not in alternativas:
            r = input("Use apenas A, B, C, D ou E: ").strip().upper()
        respostas.append(r)
    acertos = sum(a == b for a, b in zip(gabarito, respostas))
    erros = 25 - acertos
    print("Quantidade de acertos:", acertos)
    print("Quantidade de erros:", erros)
    print(f"Percentual de aproveitamento: {acertos/25*100:.2f}%")


# QUESTÃO 22
def q22():
    aluno_a = set(input("Linguagens conhecidas pelo Aluno A, separadas por vírgula: ").split(","))
    aluno_b = set(input("Linguagens conhecidas pelo Aluno B, separadas por vírgula: ").split(","))
    aluno_a = {x.strip() for x in aluno_a if x.strip()}
    aluno_b = {x.strip() for x in aluno_b if x.strip()}
    print("Todas as linguagens (união):", sorted(aluno_a | aluno_b))
    print("Conhecidas por ambos (interseção):", sorted(aluno_a & aluno_b))
    print("Conhecidas apenas pelo Aluno A:", sorted(aluno_a - aluno_b))
    print("Conhecidas apenas pelo Aluno B:", sorted(aluno_b - aluno_a))


# QUESTÃO 23
def q23():
    codigos = [ler_int(f"Código do evento {i+1}: ") for i in range(10)]
    frequencias = {}
    for codigo in codigos:
        frequencias[codigo] = frequencias.get(codigo, 0) + 1
    print("Frequência dos códigos:")
    for codigo, quantidade in sorted(frequencias.items()):
        print(f"Código {codigo}: {quantidade} ocorrência(s)")


# QUESTÃO 24
def q24():
    estudantes = []
    for i in range(10):
        nome = input(f"Nome do estudante {i+1}: ")
        n1 = ler_float("Nota da avaliação 1: ")
        n2 = ler_float("Nota da avaliação 2: ")
        n3 = ler_float("Nota da avaliação 3: ")
        media = (n1*3 + n2*4 + n3*3) / 10
        estudantes.append({"nome": nome, "nota1": n1, "nota2": n2, "nota3": n3, "media": media})
    melhor = max(estudantes, key=lambda x: x["media"])
    print("Estudante com maior média:", melhor["nome"], f"({melhor['media']:.2f})")
    with (BASE / "notas.csv").open("w", newline="", encoding="utf-8") as arq:
        campos = ["nome", "nota1", "nota2", "nota3", "media"]
        escritor = csv.DictWriter(arq, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(estudantes)
    print("Dados salvos em notas.csv")


# QUESTÃO 25
def q25():
    matriz = []
    for linha in range(4):
        valores = [ler_float(f"Sensor - linha {linha+1}, coluna {col+1}: ") for col in range(3)]
        matriz.append(valores)
    repetidos = []
    todos = [v for linha in matriz for v in linha]
    for valor in set(todos):
        if todos.count(valor) > 1:
            repetidos.append(valor)
    print("Matriz:")
    for linha in matriz:
        print(linha)
    if repetidos:
        print("Atenção: existem valores repetidos:", sorted(repetidos))
    else:
        print("Não foram encontrados valores repetidos.")


# QUESTÃO 26
def q26():
    equipamentos = []
    arquivo = BASE / "equipamentos.json"
    while True:
        print("\n1-Cadastrar equipamento  2-Listar  3-Alterar situação  0-Encerrar")
        op = input("Opção: ")
        if op == "1":
            if len(equipamentos) >= 100:
                print("Limite de 100 equipamentos atingido.")
                continue
            item = {
                "patrimonio": input("Número do patrimônio: "),
                "modelo": input("Modelo: "),
                "ano": ler_int("Ano de fabricação: "),
                "situacao": input("Situação (EMPRÉSTIMO ou BAIXADO): ").strip().upper(),
                "setor": input("Setor onde está instalado: ")
            }
            if item["situacao"] not in ("EMPRÉSTIMO", "BAIXADO"):
                print("Situação inválida; cadastro cancelado.")
                continue
            equipamentos.append(item)
        elif op == "2":
            for e in equipamentos:
                print(e)
            for situacao in ("EMPRÉSTIMO", "BAIXADO"):
                print(f"Quantidade em {situacao}: {sum(e['situacao']==situacao for e in equipamentos)}")
        elif op == "3":
            patrimonio = input("Patrimônio do equipamento: ")
            encontrado = next((e for e in equipamentos if e["patrimonio"] == patrimonio), None)
            if encontrado:
                nova = input("Nova situação (EMPRÉSTIMO ou BAIXADO): ").strip().upper()
                if nova in ("EMPRÉSTIMO", "BAIXADO"):
                    encontrado["situacao"] = nova
                else:
                    print("Situação inválida.")
            else:
                print("Equipamento não encontrado.")
        elif op == "0":
            break
        else:
            print("Opção inválida.")
    arquivo.write_text(json.dumps(equipamentos, ensure_ascii=False, indent=4), encoding="utf-8")
    print("Cadastros salvos em equipamentos.json")


# QUESTÃO 27
def q27():
    contatos = []
    arquivo = BASE / "agenda.txt"
    while True:
        nome = input("Nome (ENTER para encerrar cadastro): ").strip()
        if not nome:
            break
        endereco = input("Endereço: ")
        dd = input("DD: ")
        telefone = input("Telefone: ")
        contatos.append({"nome": nome, "endereco": endereco, "dd": dd, "telefone": telefone})
    with arquivo.open("w", encoding="utf-8") as arq:
        for c in contatos:
            arq.write(f"Nome: {c['nome']}\nEndereço: {c['endereco']}\nDD: {c['dd']}\nTelefone: {c['telefone']}\n")
            arq.write("-" * 30 + "\n")
    print("Agenda salva em agenda.txt")
    print("Contatos cadastrados:", len(contatos))


# QUESTÃO 28
def q28():
    arquivo = BASE / "agenda.txt"
    if not arquivo.exists():
        print("Arquivo agenda.txt não encontrado. Execute primeiro a questão 27.")
        return
    conteudo = arquivo.read_text(encoding="utf-8").split("-" * 30)
    contatos = []
    for bloco in conteudo:
        dados = {}
        for linha in bloco.splitlines():
            if ":" in linha:
                chave, valor = linha.split(":", 1)
                dados[chave.strip()] = valor.strip()
        if dados.get("Nome"):
            contatos.append(dados)
    dd = input("Informe o DD para pesquisa: ").strip()
    encontrados = [c for c in contatos if c.get("DD") == dd]
    print(f"Quantidade de pessoas com DD {dd}: {len(encontrados)}")
    print("Nomes encontrados:", [c["Nome"] for c in encontrados])


# QUESTÃO 29
def q29():
    aprovados = reprovados = 0
    registros = []
    for i in range(10):
        nome = input(f"Nome do estudante {i+1}: ")
        n1 = ler_float("Primeira nota: ")
        n2 = ler_float("Segunda nota: ")
        media = (n1 + n2) / 2
        situacao = "APROVADO" if media >= 6 else "REPROVADO"
        aprovados += situacao == "APROVADO"
        reprovados += situacao == "REPROVADO"
        registros.append([nome, n1, n2, media, situacao])
        print(f"{nome}: média {media:.2f} - {situacao}")
    print("Aprovados:", aprovados, "| Reprovados:", reprovados)
    with (BASE / "notas.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq)
        w.writerow(["nome", "primeira_nota", "segunda_nota", "media", "situacao"])
        w.writerows(registros)
    print("Dados salvos em notas.csv")


# QUESTÃO 30 - módulo separado com as seis operações
def q30():
    from funcoes.calc import somar, subtrair, multiplicar, dividir, potencia, resto
    a = ler_float("Primeiro número: ")
    b = ler_float("Segundo número: ")
    print("1-Soma  2-Subtração  3-Multiplicação  4-Divisão  5-Potência  6-Resto")
    op = input("Operação: ")
    operacoes = {"1": somar, "2": subtrair, "3": multiplicar,
                 "4": dividir, "5": potencia, "6": resto}
    if op not in operacoes:
        print("Operação inválida.")
        return
    try:
        print("Resultado:", operacoes[op](a, b))
    except ZeroDivisionError:
        print("Não é possível dividir por zero.")


# QUESTÃO 31
def q31():
    a = {1, 2, 3, 4, 5}
    b = {4, 5, 6, 7, 8}
    print("Elementos dos dois grupos (união):", sorted(a | b))
    print("Presentes nos dois grupos:", sorted(a & b))
    print("Apenas no Grupo A:", sorted(a - b))
    print("Apenas no Grupo B:", sorted(b - a))
    print("Em nenhum dos grupos, considerando o universo 1 a 8:", sorted(set(range(1, 9)) - (a | b)))


# QUESTÃO 32
def q32():
    cavalheiros = ["Aolia", "Shaka", "Mu", "Milo"]
    print("Quantidade inicial:", len(cavalheiros))
    cavalheiros.append("Aiolos")
    cavalheiros.insert(0, "Dohko")
    cavalheiros.remove("Milo")
    removido = cavalheiros.pop(0)
    cavalheiros.sort()
    print("Cavalheiro retirado da primeira posição:", removido)
    print("Cavalheiros em ordem alfabética:")
    for nome in cavalheiros:
        print(nome)
    print("Quantidade restante:", len(cavalheiros))


# QUESTÃO 33 - POKÉDEX (POO + CRUD)
class Pokemon:
    def __init__(self, numero, nome, tipo, nivel, hp):
        self.numero = numero
        self.nome = nome
        self.tipo = tipo
        self.nivel = nivel
        self.hp = hp

    def __str__(self):
        return f"#{self.numero} {self.nome} | Tipo: {self.tipo} | Nível: {self.nivel} | HP: {self.hp}"


def q33():
    pokedex = {}
    while True:
        print("\n===== POKÉDEX =====")
        print("0-Sair  1-Cadastrar  2-Consultar  3-Atualizar  4-Excluir  5-Listar")
        op = input("Opção: ")
        if op == "0":
            break
        elif op == "1":
            numero = ler_int("Número da Pokédex: ")
            if numero in pokedex:
                print("Já existe um Pokémon com esse número.")
                continue
            nome = input("Nome: ")
            tipo = input("Tipo: ")
            nivel = ler_int("Nível: ")
            hp = ler_int("Pontos de vida (HP): ")
            pokedex[numero] = Pokemon(numero, nome, tipo, nivel, hp)
            print("Pokémon cadastrado.")
        elif op in ("2", "3", "4"):
            numero = ler_int("Número da Pokédex: ")
            if numero not in pokedex:
                print("Pokémon não encontrado.")
                continue
            if op == "2":
                print(pokedex[numero])
            elif op == "3":
                p = pokedex[numero]
                p.nome = input(f"Nome [{p.nome}]: ") or p.nome
                p.tipo = input(f"Tipo [{p.tipo}]: ") or p.tipo
                novo = input(f"Nível [{p.nivel}]: ")
                p.nivel = int(novo) if novo else p.nivel
                novo = input(f"HP [{p.hp}]: ")
                p.hp = int(novo) if novo else p.hp
                print("Pokémon atualizado.")
            else:
                del pokedex[numero]
                print("Pokémon excluído.")
        elif op == "5":
            if not pokedex:
                print("Pokédex vazia.")
            for p in pokedex.values():
                print(p)
        else:
            print("Opção inválida.")


# QUESTÃO 34
def q34():
    equipamentos = []
    while True:
        nome = input("Nome do equipamento (ENTER para encerrar): ").strip()
        if not nome:
            break
        custo = ler_float("Custo estimado do reparo: R$ ")
        equipamentos.append({"nome": nome, "custo": custo})
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return
    maior = max(equipamentos, key=lambda e: e["custo"])
    print("\nEquipamentos cadastrados:")
    for e in equipamentos:
        print(f"{e['nome']}: R$ {e['custo']:.2f}")
    print(f"Maior custo: {maior['nome']} (R$ {maior['custo']:.2f})")
    with (BASE / "equipamentos_reparo.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.DictWriter(arq, fieldnames=["nome", "custo"])
        w.writeheader()
        w.writerows(equipamentos)
    print("Dados salvos em equipamentos_reparo.csv")


# QUESTÃO 35 - CRUD de equipamentos (campos visíveis na foto)
def q35():
    equipamentos = []
    while True:
        print("\n=== CONTROLE DE MANUTENÇÃO ===")
        print("1-Cadastrar  2-Listar  3-Atualizar  4-Excluir  0-Sair")
        op = input("Opção: ")
        if op == "1":
            nome = input("Nome do equipamento: ")
            custo = ler_float("Custo estimado do reparo: R$ ")
            equipamentos.append({"nome": nome, "custo": custo})
            print("Equipamento cadastrado.")
        elif op == "2":
            if not equipamentos:
                print("Nenhum equipamento cadastrado.")
            for i, e in enumerate(equipamentos, 1):
                print(f"{i}. {e['nome']} - R$ {e['custo']:.2f}")
        elif op == "3":
            q35_listar_indices(equipamentos)
            if equipamentos:
                i = ler_int("Número do equipamento para atualizar: ") - 1
                if 0 <= i < len(equipamentos):
                    equipamentos[i]["nome"] = input("Novo nome: ")
                    equipamentos[i]["custo"] = ler_float("Novo custo: R$ ")
                else:
                    print("Número inválido.")
        elif op == "4":
            q35_listar_indices(equipamentos)
            if equipamentos:
                i = ler_int("Número do equipamento para excluir: ") - 1
                if 0 <= i < len(equipamentos):
                    equipamentos.pop(i)
                    print("Equipamento excluído.")
                else:
                    print("Número inválido.")
        elif op == "0":
            with (BASE / "equipamentos_crud.json").open("w", encoding="utf-8") as arq:
                json.dump(equipamentos, arq, ensure_ascii=False, indent=4)
            print("Dados salvos em equipamentos_crud.json")
            break
        else:
            print("Opção inválida.")


def q35_listar_indices(equipamentos):
    for i, e in enumerate(equipamentos, 1):
        print(f"{i}. {e['nome']} - R$ {e['custo']:.2f}")

# QUESTÃO 36 - CRUD de equipamentos com POO e CSV
import csv
from dataclasses import dataclass, asdict
from pathlib import Path

ARQUIVO = Path("equipamentos.csv")


@dataclass
class Equipamento:
    nome: str
    custo_reparo: float
    categoria: str = "Não informada"
    patrimonio: str = "Não informado"
    status: str = "Em uso"

    def exibir(self):
        print(
            f"Nome: {self.nome} | Custo estimado: R$ {self.custo_reparo:.2f} | "
            f"Categoria: {self.categoria} | Patrimônio: {self.patrimonio} | "
            f"Status: {self.status}"
        )

    def atualizar(self, nome, custo, categoria, patrimonio, status):
        self.nome = nome
        self.custo_reparo = custo
        self.categoria = categoria
        self.patrimonio = patrimonio
        self.status = status


def carregar_dados():
    equipamentos = []
    if ARQUIVO.exists():
        with ARQUIVO.open("r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                equipamentos.append(
                    Equipamento(
                        nome=linha["nome"],
                        custo_reparo=float(linha["custo_reparo"]),
                        categoria=linha["categoria"],
                        patrimonio=linha["patrimonio"],
                        status=linha["status"],
                    )
                )
    return equipamentos


def salvar_dados(equipamentos):
    campos = ["nome", "custo_reparo", "categoria", "patrimonio", "status"]
    with ARQUIVO.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for equipamento in equipamentos:
            escritor.writerow(asdict(equipamento))


def cadastrar_equipamento(equipamentos):
    nome = input("Nome do equipamento: ").strip()
    custo = ler_valor("Custo estimado do reparo (R$): ")
    categoria = input("Categoria: ").strip() or "Não informada"
    patrimonio = input("Número de patrimônio: ").strip() or "Não informado"
    status = input("Status: ").strip() or "Em uso"
    equipamentos.append(Equipamento(nome, custo, categoria, patrimonio, status))
    salvar_dados(equipamentos)
    print("Equipamento cadastrado com sucesso!")


def listar_equipamentos(equipamentos):
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return
    for indice, equipamento in enumerate(equipamentos, start=1):
        print(f"{indice}. ", end="")
        equipamento.exibir()


def atualizar_equipamento(equipamentos):
    listar_equipamentos(equipamentos)
    if not equipamentos:
        return
    indice = ler_inteiro("Número do equipamento que deseja atualizar: ") - 1
    if 0 <= indice < len(equipamentos):
        atual = equipamentos[indice]
        print("Digite os novos dados:")
        nome = input(f"Nome [{atual.nome}]: ").strip() or atual.nome
        custo_txt = input(f"Custo [{atual.custo_reparo:.2f}]: ").strip()
        custo = float(custo_txt.replace(",", ".")) if custo_txt else atual.custo_reparo
        categoria = input(f"Categoria [{atual.categoria}]: ").strip() or atual.categoria
        patrimonio = input(f"Patrimônio [{atual.patrimonio}]: ").strip() or atual.patrimonio
        status = input(f"Status [{atual.status}]: ").strip() or atual.status
        atual.atualizar(nome, custo, categoria, patrimonio, status)
        salvar_dados(equipamentos)
        print("Dados atualizados!")
    else:
        print("Número inválido.")


def excluir_equipamento(equipamentos):
    listar_equipamentos(equipamentos)
    if not equipamentos:
        return
    indice = ler_inteiro("Número do equipamento que deseja excluir: ") - 1
    if 0 <= indice < len(equipamentos):
        removido = equipamentos.pop(indice)
        salvar_dados(equipamentos)
        print(f"{removido.nome} foi excluído.")
    else:
        print("Número inválido.")


def exibir_maior_custo(equipamentos):
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return
    maior = max(equipamentos, key=lambda item: item.custo_reparo)
    print("Equipamento com maior custo estimado de reparo:")
    maior.exibir()


def ler_valor(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor < 0:
                print("Digite um valor igual ou maior que zero.")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Exemplo: 250.50")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro.")


def menu():
    equipamentos = carregar_dados()
    print(f"{len(equipamentos)} equipamento(s) carregado(s) do arquivo CSV.")
    while True:
        print("\\n===== SISTEMA DE MANUTENÇÃO =====")
        print("1 - Cadastrar equipamento")
        print("2 - Listar equipamentos")
        print("3 - Atualizar equipamento")
        print("4 - Excluir equipamento")
        print("5 - Exibir equipamento de maior custo")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_equipamento(equipamentos)
        elif opcao == "2":
            listar_equipamentos(equipamentos)
        elif opcao == "3":
            atualizar_equipamento(equipamentos)
        elif opcao == "4":
            excluir_equipamento(equipamentos)
        elif opcao == "5":
            exibir_maior_custo(equipamentos)
        elif opcao == "0":
            salvar_dados(equipamentos)
            print("Dados salvos. Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()

# QUESTÃO 37 - POKÉDEX (POO + CRUD + JSON)

import json
from dataclasses import dataclass, asdict
from pathlib import Path

ARQUIVO = Path("pokemons.json")


@dataclass
class Pokemon:
    nome: str
    nivel: int
    tipo: str = "Não informado"
    vida: int = 100
    ataque: int = 10

    def exibir(self):
        print(
            f"Nome: {self.nome} | Nível: {self.nivel} | Tipo: {self.tipo} | "
            f"Vida: {self.vida} | Ataque: {self.ataque}"
        )

    def subir_nivel(self, quantidade=1):
        self.nivel += quantidade

    def atualizar(self, nome, nivel, tipo, vida, ataque):
        self.nome = nome
        self.nivel = nivel
        self.tipo = tipo
        self.vida = vida
        self.ataque = ataque


def carregar_dados():
    if not ARQUIVO.exists():
        return []
    try:
        with ARQUIVO.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        return [Pokemon(**item) for item in dados]
    except (json.JSONDecodeError, TypeError, KeyError):
        print("O arquivo JSON está inválido. Uma lista vazia será iniciada.")
        return []


def salvar_dados(pokemons):
    with ARQUIVO.open("w", encoding="utf-8") as arquivo:
        json.dump([asdict(p) for p in pokemons], arquivo, ensure_ascii=False, indent=4)


def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f"Digite um número igual ou maior que {minimo}.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def cadastrar_pokemon(pokemons):
    nome = input("Nome do Pokémon: ").strip()
    nivel = ler_inteiro("Nível: ", 1)
    tipo = input("Tipo: ").strip() or "Não informado"
    vida = ler_inteiro("Pontos de vida: ", 0)
    ataque = ler_inteiro("Pontos de ataque: ", 0)
    pokemons.append(Pokemon(nome, nivel, tipo, vida, ataque))
    salvar_dados(pokemons)
    print("Pokémon cadastrado com sucesso!")


def listar_pokemons(pokemons):
    if not pokemons:
        print("Nenhum Pokémon cadastrado.")
        return
    for indice, pokemon in enumerate(pokemons, start=1):
        print(f"{indice}. ", end="")
        pokemon.exibir()


def atualizar_pokemon(pokemons):
    listar_pokemons(pokemons)
    if not pokemons:
        return
    indice = ler_inteiro("Número do Pokémon que deseja atualizar: ", 1) - 1
    if indice >= len(pokemons):
        print("Número inválido.")
        return

    atual = pokemons[indice]
    nome = input(f"Nome [{atual.nome}]: ").strip() or atual.nome
    nivel_txt = input(f"Nível [{atual.nivel}]: ").strip()
    nivel = int(nivel_txt) if nivel_txt else atual.nivel
    tipo = input(f"Tipo [{atual.tipo}]: ").strip() or atual.tipo
    vida_txt = input(f"Vida [{atual.vida}]: ").strip()
    vida = int(vida_txt) if vida_txt else atual.vida
    ataque_txt = input(f"Ataque [{atual.ataque}]: ").strip()
    ataque = int(ataque_txt) if ataque_txt else atual.ataque

    if nivel < 1 or vida < 0 or ataque < 0:
        print("Nível deve ser maior que zero; vida e ataque não podem ser negativos.")
        return

    atual.atualizar(nome, nivel, tipo, vida, ataque)
    salvar_dados(pokemons)
    print("Pokémon atualizado!")


def excluir_pokemon(pokemons):
    listar_pokemons(pokemons)
    if not pokemons:
        return
    indice = ler_inteiro("Número do Pokémon que deseja excluir: ", 1) - 1
    if indice < len(pokemons):
        removido = pokemons.pop(indice)
        salvar_dados(pokemons)
        print(f"{removido.nome} foi excluído.")
    else:
        print("Número inválido.")


def exibir_maior_nivel(pokemons):
    if not pokemons:
        print("Nenhum Pokémon cadastrado.")
        return
    maior = max(pokemons, key=lambda p: p.nivel)
    print("Pokémon com maior nível:")
    maior.exibir()


def menu():
    pokemons = carregar_dados()
    print(f"{len(pokemons)} Pokémon(s) carregado(s) do arquivo JSON.")
    while True:
        print("\\n===== GERENCIADOR DE POKÉMON =====")
        print("1 - Cadastrar Pokémon")
        print("2 - Listar Pokémon")
        print("3 - Atualizar Pokémon")
        print("4 - Excluir Pokémon")
        print("5 - Exibir Pokémon de maior nível")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_pokemon(pokemons)
        elif opcao == "2":
            listar_pokemons(pokemons)
        elif opcao == "3":
            atualizar_pokemon(pokemons)
        elif opcao == "4":
            excluir_pokemon(pokemons)
        elif opcao == "5":
            exibir_maior_nivel(pokemons)
        elif opcao == "0":
            salvar_dados(pokemons)
            print("Dados salvos. Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
