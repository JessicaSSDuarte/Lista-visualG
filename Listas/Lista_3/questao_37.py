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
