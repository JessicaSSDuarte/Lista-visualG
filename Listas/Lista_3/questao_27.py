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
