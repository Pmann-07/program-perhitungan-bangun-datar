import persegi
import persegi_panjang
import lingkaran
import segitiga_siku_siku
from helper import header, garis

def main():
    while True:
        header("PROGRAM HITUNG BANGUN DATAR")
        print("Pilih bangun datar:")
        print("[1] Persegi")
        print("[2] Persegi Panjang")
        print("[3] Lingkaran")
        print("[4] Segitiga Siku-Siku")
        print("[0] Keluar")
        garis()

        pilihan = input("Masukkan nomor pilihan: ").strip()

        if pilihan == "1":
            persegi.hitung()
        elif pilihan == "2":
            persegi_panjang.hitung()
        elif pilihan == "3":
            lingkaran.hitung()
        elif pilihan == "4":
            segitiga_siku_siku.hitung()
        elif pilihan == "0":
            print("\nMakasih udah pakai program ini. Semangat kuliahnya! 👋")
            break
        else:
            print("\n⚠️  Nomor menu tidak tersedia! Pilih 0 sampai 4 ya.\n")
            continue

        # Konfirmasi ulang program
        print()
        while True:
            ulang = input("Ingin hitung lagi? (y/n): ").strip().lower()
            if ulang in ("y", "n"):
                break
            print("⚠️  Ketik 'y' untuk lanjut atau 'n' untuk keluar.")

        if ulang == "n":
            print("Program telah selesai")
            break
        print("\n" * 2)

if __name__ == "__main__":
    main()