# Mutiara Putri
# 065002500017
# Tanggal: 2 Oktober 2025
# Tugas: Modul 3 latihan 1

a = float(input("Masukkan sisi pertama: "))
b = float(input("Masukkan sisi kedua: "))
c = float(input("Masukkan sisi ketiga: "))

if a + b > c and a + c > b and b + c > a: 
  if a == b == c:
      print("Segitiga Sama Sisi")
  elif a == b or a == c or b == c:
    print("Segitiga Sama Kaki")
  elif a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a:
    print("Segitiga Siku-Siku")
  else:
    print("Segitiga Sembarang")
else:
    print("Bukan segitiga (sisi tidak memenuhi syarat).")