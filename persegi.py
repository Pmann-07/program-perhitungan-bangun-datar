from helper import header, input_angka, pilih_pengukuran


def hitung():
    header("==================")
    header("Pengukuran persegi")
    header("==================")
    ukur = pilih_pengukuran()
    sisi = input_angka("\nMasukkan panjang sisi (cm): ")

    luas = sisi * sisi
    keliling = 4 * sisi

    print("\n---- HASIL PERHITUNGAN ----")
    if ukur in ("1", "3"):
        print(f"Luas persegi        : {luas:.2f} cm²")
    if ukur in ("2", "3"):
        print(f"keliling persegi   : {luas:.2f} cm")
