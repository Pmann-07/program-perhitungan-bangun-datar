def garis(panjang=40):
    print("=" * panjang)

def header (judul):
    garis()
    print(f"{judul.center(40)}")
    garis()

def input_angka (pesan):
    while True:
        try:
            nilai = float(input(pesan))
            if nilai <= 0:
                print ("Angka tidak kurang dari nol, mohon ulangi!")
                continue
            return nilai
        except ValueError:
            print("INPUT TIDAK VALID!! HARAP MASUKKAN DENGAN BENAR.")

def pilih_pengukuran():
    print("\nPilih objek yang ingin diukur:")
    print("[1] Luas")
    print("[2] Keliling")
    print("[3] Luas dan keliling")
    while True:
        pilihan = input("Masukkan pilihan (1-3): ").strip()
        if pilihan in ("1", "2", "3"):
            return pilihan
        print ("Hanya ada pilihan 1, 2, atau 3 ya!")
