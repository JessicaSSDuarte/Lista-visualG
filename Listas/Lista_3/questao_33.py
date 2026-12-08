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
