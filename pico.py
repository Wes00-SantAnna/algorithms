# Dado um vetor de números inteiros v com n elementos (0 ≤ n ≤ 10^5),
# diz-se que um índice i é um pico se v[i] é maior ou igual aos seus
# vizinhos imediatos, quando eles existirem. Implemente um algoritmo
# que encontre o índice de qualquer pico do vetor, tratando corretamente
# os casos de borda. Sempre que possível, apresente uma solução com
# complexidade O(log n).

def pico_manager_On(v):
    n = len(v)
    if n == 0:
        return -1
    if n == 1:
        return 0

    for i in range(1, n - 1):
        if v[i] >= v[i - 1] and v[i] >= v[i + 1]:
            return i

    if v[0] >= v[1]:
        return 0
    return n - 1

def pico_manager_Onlgn(v):
    if not v:
        return -1

    l, r = 0, len(v) - 1

    while l < r:
        mid = (l + r) // 2

        if v[mid] < v[mid + 1]:
            l = mid + 1
        else:
            r = mid

    return l
        

def main():
    testes = [
        [],                     # n = 0
        [7],                    # n = 1
        [1, 3, 2],              # pico no meio
        [5, 4, 3, 2],           # pico no início
        [1, 2, 3, 4],           # pico no fim
        [1, 3, 5, 4, 2],        # pico claro
        [1, 2, 1, 3, 5, 6, 4],  # múltiplos picos
    ]

    for v in testes:
        print(f"\nArray: {v}")

        p1 = pico_manager_On(v)
        print(f"O(n)    → índice {p1}, valor {v[p1] if p1 != -1 else None}")

        p2 = pico_manager_Onlgn(v)
        print(f"O(log n)→ índice {p2}, valor {v[p2] if p2 != -1 else None}")



if __name__ == "__main__":
    main()

