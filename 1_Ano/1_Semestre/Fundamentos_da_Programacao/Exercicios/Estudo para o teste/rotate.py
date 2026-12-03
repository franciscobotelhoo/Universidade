def rotate(numbers, k):
    resultado = []
    if len(numbers) == 0:
        return []
    k = k%len(numbers)
    if k == 0:
        resultado = numbers[:]
    else:
        resultado += (numbers[-k:])
        resultado += (numbers[:(len(numbers)-k)])
            
    return resultado


print(rotate([1, 2, 3, 4, 5], 2))
