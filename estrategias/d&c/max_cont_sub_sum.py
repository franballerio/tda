# dado un arreglo con numeros enteros, encontrar el subarreglo de elemtos continuos
# tal que sus elementos dan la mayor suma posible
# ej.
# [5, 3, 2, 4, -1] →  [5, 3, 2, 4]
# [5, 3, -5, 4, -1] →  [5, 3]
# [5, -4, 2, 4, -1] → [5, -4, 2, 4]
# [5, -4, 2, 4] → [5, -4, 2, 4]

def cross(nums: list[int], start: int, mid: int, end: int) -> int:
    sum = 0
    best_left = -999999999
    for i in range(mid, start - 1, -1):
        sum += nums[i]
        best_left = max(sum, best_left)

    sum = 0
    best_right = -999999999
    for j in range(mid + 1, end + 1):
        sum += nums[j]
        best_right = max(sum, best_right)

    return best_left + best_right

def max_cont_sum_aux(nums: list[int], start:int, end:int):
    # caso base --> lista de 1 numero
    if start == end:
        return nums[start]

    # buscamos la mejor suma por derecha, izquierda y cruzada
    mid = (start + end) // 2
    left = max_cont_sum_aux(nums, start, mid)
    right = max_cont_sum_aux(nums, mid + 1, end)
    crossed = cross(nums, start, mid, end)

    return max(left, right, crossed)

def max_cont_sum(nums: list[int]):
    return max_cont_sum_aux(nums, 0, len(nums) - 1)


if __name__ == "__main__" :
    s = [5, -4, 2, 4, -1]
    print(max_cont_sum(s))
