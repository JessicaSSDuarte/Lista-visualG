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
