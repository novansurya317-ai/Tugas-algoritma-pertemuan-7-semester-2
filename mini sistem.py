import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def insertion_sort(arr):
    data = arr[:]
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def main():
    database = []
    is_sorted = False

    while True:
        print("\n=== MINI SISTEM MANAJEMEN DATA ===")
        print(f"Data saat ini: {database}")
        print(f"Status: {'Terurut' if is_sorted else 'Belum Terurut'}")
        print("-" * 35)
        print("1. Input Data (Angka)")
        print("2. Urutkan Data (Sorting)")
        print("3. Cari Data (Searching)")
        print("4. Reset Data")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            try:
                val = int(input("Masukkan angka: "))
                database.append(val)
                is_sorted = False
                print(f"Berhasil menambahkan {val}.")
            except ValueError:
                print("Error: Masukkan angka yang valid!")

        elif pilihan == '2':
            if len(database) < 2:
                print("Data terlalu sedikit untuk diurutkan.")
            else:
                database = insertion_sort(database)
                is_sorted = True
                print("Data berhasil diurutkan menggunakan Insertion Sort.")

        elif pilihan == '3':
            if not is_sorted:
                print("Peringatan: Data harus diurutkan terlebih dahulu untuk Binary Search!")
                input("Tekan Enter untuk kembali...")
                continue
            
            try:
                target = int(input("Masukkan angka yang dicari: "))
                idx = binary_search(database, target)
                if idx != -1:
                    print(f"Hasil: Angka {target} ditemukan pada indeks ke-{idx}.")
                else:
                    print(f"Hasil: Angka {target} tidak ditemukan.")
            except ValueError:
                print("Error: Masukkan angka yang valid!")

        elif pilihan == '4':
            database = []
            is_sorted = False
            print("Data telah dikosongkan.")

        elif pilihan == '5':
            print("Terima kasih telah menggunakan sistem ini!")
            break
        
        else:
            print("Pilihan tidak tersedia.")
        
        input("\nTekan Enter untuk melanjutkan...")
        clear_screen()

if __name__ == "__main__":
    main()