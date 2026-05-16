import random
import timeit

# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Generate test data
sizes = [1000, 5000, 10000]
data_types = {
    "Random": lambda s: [random.randint(0, s) for _ in range(s)],
    "Sorted": lambda s: list(range(s)),
    "Reversed": lambda s: list(range(s, 0, -1))
}

for size in sizes:
    print(f"\n--- Array Size: {size} ---")
    for name, gen in data_types.items():
        print(f"Data type: {name}")
        data = gen(size)
        
        # Test Insertion Sort (skip on large reversed/random to avoid freeze)
        if size <= 10000 or name == "Sorted":
            t_ins = timeit.timeit(lambda: insertion_sort(data.copy()), number=1)
            print(f"  Insertion Sort: {t_ins:.6f}s")
        else:
            print("  Insertion Sort: Skipped (too slow)")
            
        t_merge = timeit.timeit(lambda: merge_sort(data.copy()), number=1)
        print(f"  Merge Sort:     {t_merge:.6f}s")
        
        t_tim = timeit.timeit(lambda: sorted(data.copy()), number=1)
        print(f"  Timsort:        {t_tim:.6f}s")