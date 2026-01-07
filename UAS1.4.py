def tambah(a, b): return a + b
def kurang(a, b): return a - b
def kali(a, b): return a * b
def bagi(a, b):
    if b == 0:
        return "Kesalahan: Pembagian dengan nol!"
    return a / b

print("Pilih Operasi: 1.Tambah, 2.Kurang, 3.Kali, 4.Bagi")
pilihan = input("Masukkan pilihan (1/2/3/4): ")

num1 = float(input("Angka pertama: "))
num2 = float(input("Angka kedua: "))

if pilihan == '1':
    print(f"Hasil: {tambah(num1, num2)}")
elif pilihan == '2':
    print(f"Hasil: {kurang(num1, num2)}")
elif pilihan == '3':
    print(f"Hasil: {kali(num1, num2)}")
elif pilihan == '4':
    print(f"Hasil: {bagi(num1, num2)}")
else:
    print("Pilihan tidak valid.")