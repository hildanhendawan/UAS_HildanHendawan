from database import buat_file
from perpustakaan import *

def menu():
    buat_file()

    while True:
        print("\n===== SISTEM PERPUSTAKAAN =====")
        print("1. Tambah Buku")
        print("2. Lihat Buku")
        print("3. Update Buku")
        print("4. Hapus Buku")
        print("5. Cari Buku")
        print("6. Urutkan Buku")
        print("7. Pinjam Buku")
        print("8. Kembalikan Buku")
        print("9. Lihat Antrian")
        print("10. Riwayat Pengembalian")
        print("0. Keluar")

        pilihan = input("Pilih: ")

        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            lihat_buku()

        elif pilihan == "3":
            update_buku()

        elif pilihan == "4":
            hapus_buku()

        elif pilihan == "5":
            cari_buku()

        elif pilihan == "6":
            urutkan_buku()

        elif pilihan == "7":
            pinjam_buku()

        elif pilihan == "8":
            kembalikan_buku()

        elif pilihan == "9":
            lihat_antrian()

        elif pilihan == "10":
            lihat_riwayat()

        elif pilihan == "0":
            print("Terima kasih.")
            break

        else:
            print("Pilihan tidak valid!")

menu()