v = [6, 3, 12, 4, 2, 5, 10, 1, 9, 13]

for i in range(1, len(v)):
    print(v)
    chave = v[i]
    j = i - 1

    while j >= 0 and v[j] < chave:
        v[j + 1] = v[j]
        j -= 1

    v[j + 1] = chave

print(v)
