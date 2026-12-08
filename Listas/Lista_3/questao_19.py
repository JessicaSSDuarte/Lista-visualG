# QUESTÃO 19
def q19():
    valores = [ler_int(f"Uso da CPU no instante {i+1}: ") for i in range(7)]
    print("Valores na ordem inversa:", list(reversed(valores)))
