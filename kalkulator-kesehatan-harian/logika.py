"""Class dan logika inti aplikasi."""

class Profil:
    """Menyimpan profil pengguna dan menghitung estimasi kebutuhan."""

    FAKTOR_AKTIVITAS = {
        "Sangat ringan": 1.2,
        "Ringan": 1.375,
        "Sedang": 1.55,
        "Tinggi": 1.725,
        "Sangat tinggi": 1.9,
    }

    def __init__(self, nama, jenis_kelamin, usia, berat, tinggi, aktivitas):
        self.nama = nama
        self.jenis_kelamin = jenis_kelamin
        self.usia = usia
        self.berat = berat
        self.tinggi = tinggi
        self.aktivitas = aktivitas

    def hitung_bmr(self):
        """Mifflin-St Jeor; estimasi ini digunakan untuk orang dewasa."""
        if self.usia < 18:
            raise ValueError(
                "Estimasi BMR pada aplikasi ini hanya disediakan untuk usia 18 tahun ke atas."
            )

        if self.jenis_kelamin == "Laki-laki":
            konstanta = 5
        else:
            konstanta = -161

        return round(
            (10 * self.berat) + (6.25 * self.tinggi) - (5 * self.usia) + konstanta,
            2,
        )

    def hitung_tdee(self):
        """Menghitung estimasi kebutuhan energi harian berdasarkan aktivitas."""
        bmr = self.hitung_bmr()
        faktor = self.FAKTOR_AKTIVITAS.get(self.aktivitas)
        if faktor is None:
            raise ValueError("Pilihan aktivitas tidak dikenal.")
        return round(bmr * faktor, 2)

    def hitung_kebutuhan_air(self):
        """Estimasi edukatif sederhana 30 ml/kg, bukan resep medis."""
        return round(self.berat * 30)


class Konsumsi:
    """Class induk untuk item konsumsi."""

    def __init__(self, nama, kalori):
        self.nama = nama
        self.kalori = float(kalori)

    def hitung_kalori(self):
        return round(self.kalori, 2)


class Makanan(Konsumsi):
    """Item makanan dengan jumlah porsi."""

    def __init__(self, nama, kalori, porsi):
        super().__init__(nama, kalori)
        self.porsi = float(porsi)

    def hitung_kalori(self):
        return round(self.kalori * self.porsi, 2)


class Minuman(Konsumsi):
    """Item minuman dengan volume dan kandungan kalori."""

    def __init__(self, nama, kalori, volume):
        super().__init__(nama, kalori)
        self.volume = float(volume)

    def hitung_volume(self):
        return round(self.volume, 2)

    def hitung_kalori(self):
        return round(self.kalori, 2)
