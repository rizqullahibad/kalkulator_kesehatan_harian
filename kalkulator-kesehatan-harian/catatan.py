"""Pengelolaan daftar makanan yang dikonsumsi."""

from logika import Makanan


class CatatanMakan:
    def __init__(self):
        self.daftar_makanan = []

    def tambah_makanan(self, nama, kalori_per_porsi, porsi):
        makanan = Makanan(nama, kalori_per_porsi, porsi)
        self.daftar_makanan.append({
            "nama": makanan.nama,
            "kalori_per_porsi": makanan.kalori,
            "porsi": makanan.porsi,
            "total_kalori": makanan.hitung_kalori(),
        })
        return self.daftar_makanan[-1]

    def hapus_makanan(self, indeks):
        if 0 <= indeks < len(self.daftar_makanan):
            return self.daftar_makanan.pop(indeks)
        raise IndexError("Catatan makanan tidak ditemukan.")

    def total_kalori(self):
        return round(
            sum(item["total_kalori"] for item in self.daftar_makanan), 2
        )

    def ambil_semua(self):
        return list(self.daftar_makanan)
