def calcular_disponibilidade(total, indisponivel):

    disponibilidade = ((total - indisponivel) / total) * 100

    return disponibilidade


resultado = calcular_disponibilidade(100, 5)

print("Disponibilidade:", resultado, "%")