def column_number(name):
    resultado = 0
    for char in name:
        resultado = resultado * 26 + (ord(char)-64)
    return resultado

def column_name(n):
    res = ''
    while n > 0:
        n = n - 1
        resto = n % 26
        res = chr(resto+65) + res
        n = n // 26 
    return res

def column_after(name, k):
    n = column_number(name)
    return column_name(n + k)
