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
