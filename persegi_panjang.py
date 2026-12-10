from helper import header, input_angka, pilih_pengukuran


def hitung():
    header("==========================")
    header("Pengukuran persegi panjang")
    header("==========================")
    ukur = pilih_pengukuran()
    panjang = input_angka("\nMasukkan panjang (cm): ")
    lebar = input_angka("Masukkan lebar (cm) :")

    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)

    print("\n---- HASIL PERHITUNGAN ----")
    if ukur in ("1", "3"):
        print(f"Luas persegi Panjang        : {luas:.2f} cm²")
    if ukur in ("2", "3"):
        print(f"keliling persegi Panjang    : {luas:.2f} cm")
