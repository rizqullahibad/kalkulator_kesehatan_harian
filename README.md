# Kalkulator Kesehatan Harian

Aplikasi web edukatif untuk mahasiswa yang menyediakan:
1. Kalkulator BMI.
2. Estimasi kebutuhan kalori dan air.
3. Pencatatan makanan dan air minum.
4. Ringkasan catatan harian.

## Teknologi
- Python
- Streamlit

## Struktur proyek
```text
kalkulator-kesehatan-harian/
├── app.py
├── bmi.py
├── logika.py
├── catatan.py
├── ringkasan.py
├── validasi.py
├── requirements.txt
└── README.md
```

## Persiapan
Gunakan Python 3.10 atau lebih baru. Buka terminal pada folder proyek, lalu jalankan:

```bash
python -m venv .venv
```

Aktifkan lingkungan virtual:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**Windows Command Prompt**
```cmd
.venv\\Scripts\\activate.bat
```

Pasang dependensi:

```bash
python -m pip install -r requirements.txt
```

## Menjalankan aplikasi
```bash
streamlit run app.py
```

## Catatan rumus dan batasan
- BMI dihitung dari berat (kg) dibagi tinggi (m) kuadrat.
- Kategori BMI yang ditampilkan adalah kategori dewasa. Untuk usia di bawah 18 tahun, interpretasi memerlukan acuan usia dan jenis kelamin.
- BMR menggunakan rumus Mifflin-St Jeor untuk orang dewasa.
- TDEE dihitung dengan mengalikan BMR dan faktor aktivitas yang dipilih.
- Referensi air dihitung secara sederhana sebesar 30 ml/kg. Ini bukan rekomendasi medis atau target wajib.
- Kalori makanan dimasukkan oleh pengguna berdasarkan informasi yang dimiliki. Hasil sangat bergantung pada ketepatan input.
- Data disimpan di sesi aplikasi. Data dapat hilang ketika sesi Streamlit berakhir atau aplikasi dimulai ulang.

## Penanggung jawab modul (rancangan pembagian)
- `bmi.py`: fungsi BMI.
- `logika.py`: class Profil, Konsumsi, Makanan, dan Minuman.
- `catatan.py`: pengelolaan catatan makanan.
- `validasi.py`: validasi input.
- `ringkasan.py`: perhitungan ringkasan.
- `app.py`: antarmuka dan integrasi.

## Peringatan
Aplikasi ini dibuat untuk tujuan pembelajaran dan pencatatan sederhana, bukan alat diagnosis, pengganti dokter, atau alat untuk menentukan diet. Jika pengguna memiliki kondisi kesehatan khusus, mintalah panduan tenaga kesehatan.
