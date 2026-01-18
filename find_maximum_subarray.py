import time

def brutal_force(v):
    if not v: 
        return None

    size = len(v)
    if size == 1: 
        return v[0]

    value_max = float('-inf')

    for i in range(size):
        aux = 0
        for j in range(i, size):
            aux += v[j]
            if aux > value_max:
                value_max = aux

    return value_max

def max(a, b, c=None):
    if c is None:
        return a if a > b else b
    return max(max(a, b), c)

def maxCrossingSum(arr, l, m, h):

    # Include elements on the left of mid
    leftSum = float('-inf')
    sum = 0
    for i in range(m, l - 1, -1):
        sum += arr[i]
        leftSum = max(leftSum, sum)

    # Include elements on the right of mid
    rightSum = float('-inf')
    sum = 0
    for i in range(m, h + 1):
        sum += arr[i]
        rightSum = max(rightSum, sum)

    # Return the maximum of left sum, right sum, and their combination
    return max(leftSum + rightSum - arr[m], leftSum, rightSum)

def MaxSum(arr, l, h):
    if l > h:
        return float('-inf')
    if l == h:

        # Base case: one element
        return arr[l]

    # Find the middle point
    m = l + (h - l) // 2

    # Return the maximum of three cases
    return max(
        MaxSum(arr, l, m),
        MaxSum(arr, m + 1, h),
        maxCrossingSum(arr, l, m, h),
    )

def maxSubarraySum(arr):
    return MaxSum(arr, 0, len(arr) - 1)


def main() -> None:
   
    v = [-2, 1, -3, 4, -1, 2, 1, -5, 4] * 10000

    start = time.perf_counter()
    brutal_results = brutal_force(v)
    end = time.perf_counter()

    print(f"O resultado para força bruta: {brutal_results}")
    print(f"Tempo decorrido: {end - start:.6f} segundos")

    print("*"*80)

    start = time.perf_counter()
    divider_and_conquer = maxSubarraySum(v)
    end = time.perf_counter()

    print(f"O resultado para divisão e conquista: {divider_and_conquer}")
    print(f"Tempo decorrido: {end - start:.6f} segundos")

if __name__ == "__main__":
    main()