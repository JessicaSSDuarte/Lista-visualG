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
