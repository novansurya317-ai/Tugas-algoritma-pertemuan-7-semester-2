import copy

def bubble_sort(arr):
    n = len(arr)
    comparisons = 0
    data = copy.deepcopy(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data, comparisons

def insertion_sort(arr):
    comparisons = 0
    data = copy.deepcopy(arr)
    
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        
        while j >= 0:
            comparisons += 1
            if data[j] > key:
                data[j + 1] = data[j]
                j -= 1
            else:
                break
        data[j + 1] = key
        
    return data, comparisons

data_awal = [64, 34, 25, 12, 22, 11, 90, 5, 40, 18, 9, 70, 1, 55, 33, 44, 80, 10, 15, 60]

hasil_bubble, comp_bubble = bubble_sort(data_awal)

hasil_insertion, comp_insertion = insertion_sort(data_awal)

print(f"Data Awal   : {data_awal}")
print(f"Data Terurut: {hasil_bubble}")
print("-" * 40)
print(f"Hasil Perbandingan (Comparisons):")
print(f"1. Bubble Sort    : {comp_bubble} kali")
print(f"2. Insertion Sort : {comp_insertion} kali")