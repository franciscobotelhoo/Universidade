def increment_copy(matrix):
    resultado = []
    for n in matrix:
        nova_linha = []
        for v in n:
            nova_linha.append(v + 1)
        resultado.append(nova_linha)
    return resultado
