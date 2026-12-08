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
