# QUESTÃO 22
def q22():
    aluno_a = set(input("Linguagens conhecidas pelo Aluno A, separadas por vírgula: ").split(","))
    aluno_b = set(input("Linguagens conhecidas pelo Aluno B, separadas por vírgula: ").split(","))
    aluno_a = {x.strip() for x in aluno_a if x.strip()}
    aluno_b = {x.strip() for x in aluno_b if x.strip()}
    print("Todas as linguagens (união):", sorted(aluno_a | aluno_b))
    print("Conhecidas por ambos (interseção):", sorted(aluno_a & aluno_b))
    print("Conhecidas apenas pelo Aluno A:", sorted(aluno_a - aluno_b))
    print("Conhecidas apenas pelo Aluno B:", sorted(aluno_b - aluno_a))
