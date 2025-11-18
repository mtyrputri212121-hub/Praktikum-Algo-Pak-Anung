# Mutiara Putri
# 065002500017
# Tanggal: 25 September 2025
# Tugas: Latihan 2

import math
print("Silahkan isi lattitude dan longtidenya untuk menentukan jarak antar 2 titik yang di cari")

r = 6371 # dalam kilo meter
titiksatu = input("masukkan nama titik pertama permukaan: ")
titikkedua = input("masukkan nama titik kedua permukaan: ")
lat1 = float(input("lattitude1:"))
long1 = float(input("longttide1:"))
lat2 = float(input("lattitude2:"))
long2 = float(input("longttide2:"))
lat1_rad = math.radians(lat1)
long1_rad = math.radians(long1)
lat2_rad = math.radians(lat2)
long2_rad = math.radians(long2)
dlon = long2_rad - long1_rad
dlat = lat2_rad - lat1_rad
a = math.sin(dlat/2)**2 + math.cos(lat1_rad)*math.cos(lat2_rad)*math.sin(dlon/2)**2
c = 2 *math.atan2(math.sqrt(a), math.sqrt(1-a))
jarak = r * c
print("jarak antara 2 titik tersebut adalah: ", jarak,"km")
