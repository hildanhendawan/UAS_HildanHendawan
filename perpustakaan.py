from collections import deque
from database import baca_buku, simpan_buku

antrian_peminjaman = deque()
riwayat_pengembalian = []

def tambah_buku():
    buku = baca_buku()

    id_buku = input("ID Buku : ")

    if id_buku in buku:
        print("ID sudah ada!")
        return

    judul = input("Judul    : ")
    penulis = input("Penulis  : ")
    stok = int(input("Stok     : "))

    buku[id_buku] = {
        "judul": judul,
        "penulis": penulis,
        "stok": stok
    }

    simpan_buku(buku)
    print("Buku berhasil ditambahkan!")

def lihat_buku():
    buku = baca_buku()

    if not buku:
        print("Belum ada data.")
        return

    print("\n=== DAFTAR BUKU ===")

    for id_buku, data in buku.items():
        print(
            f"ID: {id_buku} | "
            f"{data['judul']} | "
            f"{data['penulis']} | "
            f"Stok: {data['stok']}"
        )

def update_buku():
    buku = baca_buku()

    id_buku = input("Masukkan ID Buku: ")

    if id_buku not in buku:
        print("Buku tidak ditemukan!")
        return

    buku[id_buku]["judul"] = input("Judul Baru   : ")
    buku[id_buku]["penulis"] = input("Penulis Baru : ")
    buku[id_buku]["stok"] = int(input("Stok Baru    : "))

    simpan_buku(buku)
    print("Data berhasil diupdate!")

def hapus_buku():
    buku = baca_buku()

    id_buku = input("Masukkan ID Buku: ")

    if id_buku not in buku:
        print("Buku tidak ditemukan!")
        return

    del buku[id_buku]

    simpan_buku(buku)
    print("Buku berhasil dihapus!")

def cari_buku():
    buku = baca_buku()

    keyword = input("Cari Judul: ").lower()

    ditemukan = False

    for id_buku, data in buku.items():
        if keyword in data["judul"].lower():
            print(
                f"ID: {id_buku} | "
                f"{data['judul']} | "
                f"{data['penulis']} | "
                f"Stok: {data['stok']}"
            )
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")

def urutkan_buku():
    buku = baca_buku()

    hasil = sorted(
        buku.items(),
        key=lambda x: x[1]["judul"].lower()
    )

    print("\n=== BUKU TERURUT ===")

    for id_buku, data in hasil:
        print(
            f"ID: {id_buku} | "
            f"{data['judul']} | "
            f"{data['penulis']} | "
            f"Stok: {data['stok']}"
        )

def pinjam_buku():
    buku = baca_buku()

    id_buku = input("ID Buku: ")
    nama = input("Nama Peminjam: ")

    if id_buku not in buku:
        print("Buku tidak ditemukan!")
        return

    if buku[id_buku]["stok"] <= 0:
        print("Stok habis!")
        return

    buku[id_buku]["stok"] -= 1

    antrian_peminjaman.append({
        "nama": nama,
        "id_buku": id_buku
    })

    simpan_buku(buku)

    print("Peminjaman berhasil!")

def lihat_antrian():
    if not antrian_peminjaman:
        print("Antrian kosong.")
        return

    print("\n=== ANTRIAN PEMINJAMAN ===")

    for data in antrian_peminjaman:
        print(
            f"{data['nama']} "
            f"(ID Buku: {data['id_buku']})"
        )

def kembalikan_buku():
    buku = baca_buku()

    id_buku = input("ID Buku: ")

    if id_buku not in buku:
        print("Buku tidak ditemukan!")
        return

    buku[id_buku]["stok"] += 1

    riwayat_pengembalian.append(id_buku)

    simpan_buku(buku)

    print("Buku berhasil dikembalikan!")

def lihat_riwayat():
    if not riwayat_pengembalian:
        print("Belum ada pengembalian.")
        return

    print("\n=== RIWAYAT PENGEMBALIAN ===")

    for data in reversed(riwayat_pengembalian):
        print(f"ID Buku: {data}")