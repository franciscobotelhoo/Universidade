n = int(input())

h = n // 3600
m = (n % 3600) // 60
s = (n % 3600) % 60
res = ''
if n == 0:
    print('0 s')
else:
    if h != 0:
        res += f'{h} h'
    if m != 0:
        res += f' {m} min'
    if s != 0:
        res += f' {s} s'
    print(res.strip())