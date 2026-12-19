"""Fungsi validasi input aplikasi."""

def validasi_profil(nama, usia, berat, tinggi, jenis_kelamin, aktivitas):
    if not str(nama).strip():
        return False, "Nama tidak boleh kosong."
    if not isinstance(usia, (int, float)) or usia < 1 or usia > 120:
        return False, "Usia harus antara 1 sampai 120 tahun."
    if not isinstance(berat, (int, float)) or berat <= 0 or berat > 500:
        return False, "Berat harus lebih dari 0 dan masuk akal."
    if not isinstance(tinggi, (int, float)) or tinggi <= 0 or tinggi > 300:
        return False, "Tinggi harus lebih dari 0 dan masuk akal."
    if jenis_kelamin not in ("Laki-laki", "Perempuan"):
        return False, "Pilih jenis kelamin yang tersedia."
    if aktivitas not in ("Sangat ringan", "Ringan", "Sedang", "Tinggi", "Sangat tinggi"):
        return False, "Pilih tingkat aktivitas yang tersedia."
    return True, "Data profil valid."


def validasi_makanan(nama, kalori, porsi):
    if not str(nama).strip():
        return False, "Nama makanan tidak boleh kosong."
    if not isinstance(kalori, (int, float)) or kalori < 0:
        return False, "Kalori per porsi tidak boleh negatif."
    if not isinstance(porsi, (int, float)) or porsi <= 0:
        return False, "Porsi harus lebih dari 0."
    return True, "Data makanan valid."


def validasi_volume_air(volume):
    if not isinstance(volume, (int, float)) or volume <= 0:
        return False, "Volume air harus lebih dari 0 ml."
    if volume > 10000:
        return False, "Periksa kembali volume yang dimasukkan."
    return True, "Volume air valid."
