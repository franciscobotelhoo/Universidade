def common_letters(words):
    if len(words) == 0:
        return []
    letras = set(words[0])
    for word in words[1:]:
        letras = letras & set(word)
    return sorted(letras)

print(common_letters(["banana", "cabana", "bandana"]))  # ['a', 'b', 'n']
print(common_letters(["abc"]))                          # ['a', 'b', 'c']
print(common_letters(["abc", "xyz"]))                   # []
print(common_letters([]))                               # []
print(common_letters(["", "a"]))                        # []
print(common_letters(["aa", "b"]))                      # []