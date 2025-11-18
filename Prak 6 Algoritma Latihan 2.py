# Nama: Mutiara Putri
# NIM: 065002500017
# Modul 6: Latihan 2

def is_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

def jumlah_hari(bulan, tahun):
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif bulan in [4, 6, 9, 11]:
        return 30
    elif bulan == 2:
        if is_kabisat(tahun):
            return 29
        else:
            return 28

print("Program ini akan menentukan jumlah hari dalam bulan tertentu")
while True:
    print("\nMasukkan 0 untuk menghentikan program")
    bulan = int(input("masukkan bulan (1-12): "))
    if bulan == 0:
        print("Terima kasih sudah menggunakan program saya, sampai berjumpa lagi.")
        break
    if bulan < 1 or bulan > 12:
        print("Bulan tidak valid! Silakan masukkan angka 1–12.")
        continue
    if bulan == 2:
        tahun = int(input("masukkan tahun (e.g., 2021): "))
        print(f"{jumlah_hari(bulan, tahun)} hari dalam sebulan")
    else:
        print(f"{jumlah_hari(bulan, 0)} hari dalam sebulan")
