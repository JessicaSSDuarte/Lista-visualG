#Questão 26 – Cálculo de comissão

def calcular_comissao(valor):
    """Calcula a comissão de 10% sobre um serviço."""
    comissao = valor * 0.10
    return comissao


valor = float(input("Digite o valor do serviço: "))

comissao = calcular_comissao(valor)

print("Comissão do técnico: R$", comissao)
