def top_students(grades, n):
    ordenado = sorted(grades, key= lambda x: (-x[1], x[0]))
    return [name for name, grade in ordenado[:n]]

grades = [("ana", 15), ("bruno", 8), ("carla", 18), ("duarte", 15)]
print(top_students(grades, 2))     # ['carla', 'ana']
print(top_students(grades, 3))     # ['carla', 'ana', 'duarte']
print(top_students([], 3))         # []