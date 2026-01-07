def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0
    
    for hari in range(hari_kerja):
        if jam_kerja_per_hari > 8:
            jam_normal = 8
            jam_lembur = jam_kerja_per_hari - 8
            gaji_hari_ini = (jam_normal * tarif_per_jam) + (jam_lembur * tarif_per_jam * 1.5)
        else:
            gaji_hari_ini = jam_kerja_per_hari * tarif_per_jam
            
        total_gaji += gaji_hari_ini
        
    return total_gaji

tarif = float(input("Masukkan tarif gaji per jam: "))
jam_harian = float(input("Masukkan jam kerja per hari: "))
total_hari = int(input("Masukkan jumlah hari kerja dalam sebulan: "))

hasil_akhir = hitung_gaji(tarif, jam_harian, total_hari)
print(f"Total gaji bulanan: Rp {hasil_akhir:,.2f}")