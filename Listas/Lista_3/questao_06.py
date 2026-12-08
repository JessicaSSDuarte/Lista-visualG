# QUESTÃO 06
def q06():
    codigos = input("Informe os códigos do primeiro grupo separados por espaço: ").split()
    codigos2 = input("Informe os códigos do segundo grupo separados por espaço: ").split()
    conjunto1, conjunto2 = set(codigos), set(codigos2)
    comuns = sorted(conjunto1 & conjunto2)
    print("Identificadores presentes nos dois grupos:", comuns)
