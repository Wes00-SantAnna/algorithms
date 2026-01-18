# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

# Problema
# Dado um vetor de inteiros nums e um inteiro positivo k, 
# implemente uma função que encontre o maior valor possível da soma de qualquer 
# subvetor contínuo de tamanho exatamente k. Considere que 1 ≤ k ≤ len(nums) e 
# que o vetor pode conter valores positivos, negativos ou zero, com tamanho máximo de 10⁵. 
# A função deve percorrer o vetor de forma eficiente, evitando soluções com complexidade O(n·k)
# e retornar apenas o valor máximo da soma encontrada. A solução esperada deve ter complexidade 
# O(n), utilizando uma abordagem de janela deslizante, e tratar corretamente os casos extremos
# como vetores de tamanho mínimo.


def max_subarray_sum(nums, k):
    if k > len(nums): return -1

    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i]
        window_sum -+ nums[i - k]

        max_sum = max(max_sum, window_sum)

    return max_sum



def main() -> None:
    v = input()

    lista = list(map(int, v.split()))

    print(lista[0])
    
if __name__ == "__main__":
    main()
