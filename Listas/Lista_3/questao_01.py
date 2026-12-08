# QUESTÃO 01
import csv
import json

from lista_python_vscode.main import BASE, ler_float, ler_int


def q01():
    anterior = 0
    for ciclo in range(10):
        print(f"Ciclo: {ciclo} | Anterior: {anterior} | Soma: {ciclo + anterior}")
        anterior = ciclo
