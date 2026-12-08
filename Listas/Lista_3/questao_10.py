# QUESTÃO 10
def q10():
    medidas = [ler_float(f"Latência da medição {i+1} (ms): ") for i in range(10)]
    print(f"Menor latência registrada: {min(medidas):.2f} ms")
