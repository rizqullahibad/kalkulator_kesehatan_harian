"""Fungsi kalkulator BMI untuk proyek Kalkulator Kesehatan Harian."""

def hitung_bmi(berat, tinggi):
    """Menghitung BMI. Berat dalam kg dan tinggi dalam cm."""
    if berat <= 0:
        raise ValueError("Berat harus lebih dari 0 kg.")
    if tinggi <= 0:
        raise ValueError("Tinggi harus lebih dari 0 cm.")

    tinggi_meter = tinggi / 100
    bmi = berat / (tinggi_meter ** 2)
    return round(bmi, 2)


def kategori_bmi(bmi, usia=None):
    """
    Mengembalikan kategori BMI dewasa.
    Untuk pengguna di bawah 18 tahun, BMI perlu dinilai berdasarkan
    usia dan jenis kelamin sehingga kategori dewasa tidak digunakan.
    """
    if usia is not None and usia < 18:
        return "Perlu penilaian BMI berdasarkan usia dan jenis kelamin"

    if bmi < 18.5:
        return "Kurus"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Gemuk"
    return "Obesitas"
