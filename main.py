from utils import konversi_suhu

print("=== KONVERSI SUHU ===")

try:
    nilai = float(input("Masukkan nilai suhu: "))
    dari = input("Dari satuan (C/F/K): ")
    ke = input("Ke satuan (C/F/K): ")

    hasil = konversi_suhu(nilai, dari, ke)
    print("Hasil:", hasil)

except ValueError:
    print("Error: Nilai suhu harus berupa angka.")
