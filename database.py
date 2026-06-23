import csv
import os

FILE_BUKU = "buku.csv"

def buat_file():
    if not os.path.exists(FILE_BUKU):
        with open(FILE_BUKU, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "judul", "penulis", "stok"])

def baca_buku():
    buku = {}

    with open(FILE_BUKU, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            buku[row["id"]] = {
                "judul": row["judul"],
                "penulis": row["penulis"],
                "stok": int(row["stok"])
            }

    return buku

def simpan_buku(buku):
    with open(FILE_BUKU, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["id", "judul", "penulis", "stok"])

        for id_buku, data in buku.items():
            writer.writerow([
                id_buku,
                data["judul"],
                data["penulis"],
                data["stok"]
            ])