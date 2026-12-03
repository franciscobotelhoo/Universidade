""" def second_largest(numbers):
    if len(numbers) == 0:
        return None
    maior = max(numbers)
    segundo = None
    for n in numbers:
        if n < maior:
            if segundo == None or n > segundo:
                segundo = n
    return segundo """
    
    
def second_largest(numbers):
    if len(numbers) == 0:
        return None
    second = []
    for i in numbers:
        if i != max(numbers):
            second.append(i)
        else:
            continue
    if len(second) == 0:
        return None
    else:
        return max(second)   

print(second_largest([3, 8, 1, 6]))