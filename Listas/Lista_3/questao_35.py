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
