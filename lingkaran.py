import math
from helper import header, input_angka, pilih_pengukuran

def hitung():
    header("====================")
    header("Pengukuran lingkaran")
    header("====================")
    ukur = pilih_pengukuran()
    r = input_angka("\nMasukkan jari - jari (cm): ")

    luas = math.pi * (r ** 2)
    keliling = 2 * math.pi * r

    print("\n---- HASIL PERHITUNGAN ----")
    if ukur in ("1", "3"):
        print(f"Luas lingkaran        : {luas:.2f} cm²")
    if ukur in ("2", "3"):
        print(f"keliling lingkaran    : {luas:.2f} cm")
