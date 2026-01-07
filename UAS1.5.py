usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 5:
    kategori = "Balita"
elif 6 <= usia <= 12:
    kategori = "Anak-anak"
elif 13 <= usia <= 17:
    kategori = "Remaja"
elif 18 <= usia <= 59:
    kategori = "Dewasa"
else:
    kategori = "Lansia"

print(f"Kategori usia Anda adalah: {kategori}")