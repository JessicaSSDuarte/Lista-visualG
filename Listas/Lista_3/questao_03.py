# QUESTÃO 03
def q03():
    latencias = []
    for i in range(10):
        latencias.append(ler_float(f"Latência do teste {i+1} (ms): "))
    adequados = [x for x in latencias if x <= 100]
    altos = [x for x in latencias if x > 100]
    print("Testes com latência <= 100 ms:", len(adequados))
    print("Testes com latência > 100 ms:", len(altos))
    print(f"Média das latências: {sum(latencias)/len(latencias):.2f} ms")
    print(f"Maior latência: {max(latencias):.2f} ms")
