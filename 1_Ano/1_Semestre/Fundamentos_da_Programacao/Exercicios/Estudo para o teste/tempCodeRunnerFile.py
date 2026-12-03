def group_by_length(words):
    resultado = {}
    for word in words:
        if len(word) in resultado:
            resultado[len(word)].append(word)
        else:
            resultado[len(word)] = [word]
    return resultado

print(group_by_length(["a", "bb", "cc", "d"]))
print(group_by_length(["hello"]))
print(group_by_length([]))
print(group_by_length(['', 'a', 'b']))
print(group_by_length(['a' , 'aa', 'bb', 'a', 'aa']))