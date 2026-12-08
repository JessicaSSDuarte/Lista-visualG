# QUESTÃO 31
def q31():
    a = {1, 2, 3, 4, 5}
    b = {4, 5, 6, 7, 8}
    print("Elementos dos dois grupos (união):", sorted(a | b))
    print("Presentes nos dois grupos:", sorted(a & b))
    print("Apenas no Grupo A:", sorted(a - b))
    print("Apenas no Grupo B:", sorted(b - a))
    print("Em nenhum dos grupos, considerando o universo 1 a 8:", sorted(set(range(1, 9)) - (a | b)))
