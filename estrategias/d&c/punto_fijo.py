# dado un arreglo de numeros enteros ordenados crecientemente.
# determinar si existe un i tal que a[i] = i

def fixed_aux(nums: list[int], start: int, end: int):
    if (start > end or nums[start] > start):
        return False
        
    mid = (start + end) // 2
    if (nums[mid] == mid):
        return True

    return fixed_aux(nums, start, mid - 1) if (nums[mid] > mid) else fixed_aux(nums, mid + 1, end) 
    

def fixed_point(nums: list[int]):
    return fixed_aux(nums, 0, len(nums) - 1)

if __name__ == "__main__":
    a = [-3, -1, 2, 5, 8]
    b = []
    c = [-10, -5, 0, 3, 7]
    d = [-4, -1, 1, 4, 9]
    e = [0, 2, 5, 8, 12]
    print(fixed_point(a))
    print(fixed_point(b))
    print(fixed_point(c))
    print(fixed_point(d))
    print(fixed_point(e))
