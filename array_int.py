# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///


# Problema:
    # Dado um array de inteiros `nums` e um inteiro `k`, retorne os `k` números que aparecem com maior frequência no array, em qualquer ordem. 
    # O array pode conter números negativos, seu tamanho pode chegar a (10^5), e a solução deve ser eficiente, idealmente com complexidade melhor que (O(n \log n)), 
    # evitando a ordenação completa dos elementos.


def counter_ineficiente(arr, k):
    unique = list(set(arr))                         # minha implementação: a idéia seria percorrer cada elemento do array e fazer um comparação com um set
    counts = []                                     # No entanto ela é ineficiente porquer tem complexidade (O(n * u))

    for value in unique:
        count = 0
        for num in arr:
            if num == value:
                count += 1
        counts.append((value, count))

    counts.sort(key=lambda x: x[1], reverse=True)
    return [value for value, _ in counts[:k]]


def counter_eficiente(arr, k):
    freq = {}                                       # para problemas de frequêcias, dicionários são a melhor opção de estrutura de dados 
                                                    # porque consegue guardar o valor e a frequência do valor em O(n)

    for num in arr:
        freq[num] = freq.get(num, 0) + 1            # este loop já me garante os valores e suas frequências. 


    buckets = [[] for _ in range(len(arr) + 1)]

    for num, f in freq.items():
        buckets[f].append(num)

    results = []

    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            results.append(num)
            if len(results) == k:
                return results
            

def main() -> None:
    arr = input()
    k = int(input())

    total = counter_ineficiente(arr, k)

    total2 = counter_eficiente(arr, k)

    print(total)

    print("#"*60)

    print(total2)


if __name__ == "__main__":
    main()