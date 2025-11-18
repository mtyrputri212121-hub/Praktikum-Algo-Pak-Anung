# Nama: Mutiara Putri
# NIM: 065002500017
# Praktikum 7 Latihan 1

def cek_prima(x):
    if x <= 1:
        return False
    elif x == 2:
        return True
    else:
        for i in range(2, x):
            if x % i == 0:
                return False
    return True

def tampilkan_hasil_prima(angka, status):
    if status:
        print(f"{angka} adalah bilangan Prima")
    else:
        print(f"{angka} bukanlah bilangan Prima")

angka_input = int(input("Masukkan angka: "))
status = cek_prima(angka_input)
tampilkan_hasil_prima(angka_input, status)