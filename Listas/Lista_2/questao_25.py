#Questão 25 – Filtrar tempos de resposta


def filtrar_tempos(tempos, limite_inferior, limite_superior):
    """Filtra os tempos dentro dos limites informados."""

    resultado = []

    for tempo in tempos:
        if limite_inferior <= tempo <= limite_superior:
            resultado.append(tempo)

    print("Tempos filtrados:", resultado)


tempos = [15, 22, 35, 48, 60, 75, 90, 120]

limite_inferior = 35
limite_superior = 75

filtrar_tempos(tempos, limite_inferior, limite_superior)
