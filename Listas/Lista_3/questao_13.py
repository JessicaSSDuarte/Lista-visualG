# QUESTÃO 13
def q13():
    while True:
        c = ler_float("Temperatura em Celsius: ")
        print("Fahrenheit:", (c * 9/5) + 32)
        print("Kelvin:", c + 273.15)
        opcao = input("Deseja fazer outra conversão? (s/n): ").strip().lower()
        if opcao != "s":
            break
