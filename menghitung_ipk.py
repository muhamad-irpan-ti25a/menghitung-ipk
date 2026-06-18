#Menghitung IPK Mahasiswa

jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))

total_ipk_kelas = 0

for i in range(jumlah_mahasiswa):
    print("\nData Mahasiswa ke-", i + 1)

    nama = input("Nama mahasiswa: ")
    jumlah_mk = int(input("Jumlah mata kuliah: "))

    total_bobot = 0
    total_sks = 0

    for j in range(jumlah_mk):
        print("\nMata Kuliah", j + 1)

        nama_mk = input("Nama mata kuliah: ")
        sks = int(input("SKS: "))
        nilai = input("Nilai (A/B/C/D/E): ").upper()

        if nilai == "A":
            bobot = 4
        elif nilai == "B":
            bobot = 3
        elif nilai == "C":
            bobot = 2
        elif nilai == "D":
            bobot = 1
        else:
            bobot = 0

        total_bobot = total_bobot + (bobot * sks)
        total_sks = total_sks + sks

    ipk = total_bobot / total_sks

    print("\nNama Mahasiswa :", nama)
    print("IPK :", round(ipk, 2))

    total_ipk_kelas = total_ipk_kelas + ipk

rata_rata_ipk = total_ipk_kelas / jumlah_mahasiswa

print("\n==========================")
print("Rata-rata IPK Kelas :", round(rata_rata_ipk, 2))
print("==========================")