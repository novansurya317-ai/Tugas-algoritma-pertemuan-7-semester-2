def linear_search(arr, target):
    steps = 0
    for i in range(len(arr)):
        steps += 1
        if arr[i] == target:
            return i, steps
    return -1, steps

def binary_search(arr, target):
    steps = 0
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps

data = [2, 5, 8, 12, 16, 23, 38, 45, 50, 56, 62, 70, 78, 81, 90, 93, 97, 102, 110, 125]
target_cari = 97

idx_lin, steps_lin = linear_search(data, target_cari)

idx_bin, steps_bin = binary_search(data, target_cari)

print(f"Data: {data}")
print(f"Target yang dicari: {target_cari}")
print("-" * 30)
print(f"Linear Search:")
print(f"  - Indeks ditemukan: {idx_lin}")
print(f"  - Jumlah langkah  : {steps_lin}")
print("-" * 30)
print(f"Binary Search:")
print(f"  - Indeks ditemukan: {idx_bin}")
print(f"  - Jumlah langkah  : {steps_bin}")