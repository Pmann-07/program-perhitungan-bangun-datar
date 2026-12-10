import math
from helper import header, input_angka, pilih_pengukuran

def hitung():
    header("===============================")
    header("Pengukuran segitiga siku - siku")
    header("===============================")
    ukur = pilih_pengukuran()
    alas = input_angka("\nMasukkan panjang alas (cm)  : ")
    tinggi = input_angka("Masukkan tinggi segitiga (cm): ")

    luas = 0.5 * alas * tinggi
    sisi_miring = math.sqrt(alas**2 + tinggi**2)
    keliling = alas + tinggi + sisi_miring

    print("\n--- HASIL PERHITUNGAN ---")
    if ukur in ("1", "3"):
        print(f"Luas Segitiga     : {luas:.2f} cm²")
    if ukur in ("2", "3"):
        print(f"Sisi Miring       : {sisi_miring:.2f} cm")
        print(f"Keliling Segitiga : {keliling:.2f} cm")