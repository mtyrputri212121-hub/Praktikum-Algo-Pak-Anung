# Nama: Mutiara Putri
# NIM: 065002500017
# Modul 3 Latihan 2

nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
total_belanja = int(input("Masukkan total belanja: Rp "))
kupon = input("Masukkan kode kupon (jika ada): ")

if kupon == "IKL639":
    print("Selamat, Anda mendapatkan diskon 100%.")
    diskon = 1.0
    potongan = total_belanja
    bayar = 0
else:
    if 40000 <= total_belanja <= 89999:
        diskon = 0.2
    elif 90000 <= total_belanja <= 189999:
        diskon = 0.4
    elif 190000 <= total_belanja <= 389999:
        diskon = 0.6
    elif total_belanja >= 390000:
        diskon = 0.8
    else:
        diskon = 0.0
    potongan = total_belanja * diskon
    bayar = total_belanja - potongan

print(f"Total belanja : Rp {total_belanja:,}")
print(f"Diskon        : {int(diskon*100)}%")
print(f"Potongan      : Rp {int(potongan):,}")
print(f"Total bayar   : Rp {int(bayar):,}")
print("Terima kasih sudah berbelanja!")
