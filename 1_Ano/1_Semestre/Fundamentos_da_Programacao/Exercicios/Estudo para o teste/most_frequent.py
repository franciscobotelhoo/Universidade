def most_frequent(words):
    if len(words) == 0:
        return None
    contagem = {}
    for word in words:
        if word in contagem:
            contagem[word] += 1
        else:
            contagem[word] = 1
    melhor_palavra = ''
    melhor_contagem = 0
    for key, value in contagem.items():
        if value > melhor_contagem:
            melhor_palavra = key
            melhor_contagem = value
    return melhor_palavra
    
print(most_frequent(["a", "b", "a", "c"]))
print(most_frequent(["x"]))
print(most_frequent([]))
print(most_frequent(["x", "y", "z"]))
print(most_frequent(["b", "a", "a", "b"]))
print(most_frequent(["a", "b", "c", "c"]))