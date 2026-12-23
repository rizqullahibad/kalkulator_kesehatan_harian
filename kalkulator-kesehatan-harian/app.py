import streamlit as st

from bmi import hitung_bmi, kategori_bmi
from logika import Profil
from catatan import CatatanMakan
from validasi import (
    validasi_profil,
    validasi_makanan,
    validasi_volume_air,
)
from ringkasan import ringkasan_harian

st.set_page_config(
    page_title="Kalkulator Kesehatan Harian",
    page_icon="💧",
    layout="wide",
)

st.title("🌿 Kalkulator Kesehatan Harian")
st.caption("Alat edukasi untuk mencatat beberapa indikator kesehatan harian.")

if "catatan_makan" not in st.session_state:
    st.session_state.catatan_makan = CatatanMakan()
if "air_diminum" not in st.session_state:
    st.session_state.air_diminum = 0.0
if "berat_bmi" not in st.session_state:
    st.session_state.berat_bmi = 60.0
if "tinggi_bmi" not in st.session_state:
    st.session_state.tinggi_bmi = 170.0

with st.sidebar:
    st.header("Profil Pengguna")
    nama = st.text_input("Nama", placeholder="Masukkan nama")
    jenis_kelamin = st.selectbox("Jenis kelamin", ["Laki-laki", "Perempuan"])
    usia = st.number_input("Usia (tahun)", min_value=1, max_value=120, value=20, step=1)
    berat = st.number_input("Berat (kg)", min_value=1.0, max_value=500.0, value=60.0, step=0.5)
    tinggi = st.number_input("Tinggi (cm)", min_value=1.0, max_value=300.0, value=170.0, step=0.5)
    aktivitas = st.selectbox(
        "Tingkat aktivitas",
        ["Sangat ringan", "Ringan", "Sedang", "Tinggi", "Sangat tinggi"],
        help="Pilih gambaran aktivitas harian secara umum.",
    )
    simpan_profil = st.button("Gunakan profil", use_container_width=True)

if simpan_profil:
    valid, pesan = validasi_profil(
        nama, usia, berat, tinggi, jenis_kelamin, aktivitas
    )
    if valid:
        st.session_state.profil = Profil(
            nama.strip(), jenis_kelamin, int(usia), float(berat),
            float(tinggi), aktivitas
        )
        # Salin data profil ke input kalkulator BMI
        st.session_state.berat_bmi = float(berat)
        st.session_state.tinggi_bmi = float(tinggi)
        st.success("Profil berhasil digunakan.")
    else:
        st.error(pesan)

profil = st.session_state.get("profil")

tab_bmi, tab_kebutuhan, tab_makanan, tab_ringkasan = st.tabs(
    ["⚖️ Kalkulator BMI", "🔥 Kebutuhan kalori & air",
     "🍽️ Pencatat konsumsi", "📊 Ringkasan harian"]
)

with tab_bmi:
    st.subheader("Kalkulator BMI")
    col1, col2 = st.columns(2)
    with col1:
        berat_bmi = st.number_input(
            "Berat badan (kg)", min_value=1.0, max_value=500.0,
            step=0.5, key="berat_bmi"
        )
    with col2:
        tinggi_bmi = st.number_input(
            "Tinggi badan (cm)", min_value=1.0, max_value=300.0,
            step=0.5, key="tinggi_bmi"
        )
    if st.button("Hitung BMI", key="tombol_bmi"):
        try:
            hasil = hitung_bmi(berat_bmi, tinggi_bmi)
            st.metric("Hasil BMI", hasil)
            usia_bmi = profil.usia if profil else int(usia)
            kategori = kategori_bmi(hasil, usia_bmi)
            if usia_bmi < 18:
                st.info(
                    "Untuk usia di bawah 18 tahun, kategori BMI dewasa tidak tepat. "
                    "Penilaian memerlukan acuan usia dan jenis kelamin."
                )
            else:
                st.write(f"Kategori BMI: **{kategori}**")
            st.caption(
                "BMI adalah indikator penyaringan sederhana, bukan diagnosis "
                "dan tidak menggambarkan kesehatan seseorang secara menyeluruh."
            )
        except ValueError as e:
            st.error(str(e))

with tab_kebutuhan:
    st.subheader("Estimasi kebutuhan kalori dan air")
    if profil:
        st.write(f"Profil aktif: **{profil.nama}**")
        if profil.usia < 18:
            st.info(
                "Estimasi BMR/TDEE dengan rumus pada aplikasi ini hanya ditampilkan "
                "untuk orang dewasa. Untuk usia di bawah 18 tahun, kebutuhan energi "
                "perlu dinilai dengan metode sesuai usia dan tahap pertumbuhan."
            )
        else:
            bmr = profil.hitung_bmr()
            tdee = profil.hitung_tdee()
            c1, c2 = st.columns(2)
            c1.metric("Estimasi BMR", f"{bmr:,.0f} kkal/hari")
            c2.metric("Estimasi TDEE", f"{tdee:,.0f} kkal/hari")
            st.caption(
                "Estimasi menggunakan rumus Mifflin-St Jeor dan faktor aktivitas. "
                "Angka ini bukan target diet atau pengganti saran tenaga kesehatan."
            )
        target_air = profil.hitung_kebutuhan_air()
        st.metric("Estimasi referensi air", f"{target_air:,.0f} ml/hari")
        st.caption(
            "Perhitungan sederhana 30 ml/kg hanya sebagai referensi edukatif. "
            "Kebutuhan cairan berbeda menurut cuaca, aktivitas, makanan, dan kondisi kesehatan."
        )
    else:
        st.info("Isi profil di panel kiri, lalu tekan **Gunakan profil** untuk melihat estimasi.")

with tab_makanan:
    st.subheader("Pencatat makanan")
    st.write("Masukkan perkiraan kalori per porsi berdasarkan informasi makanan yang tersedia.")
    with st.form("form_makanan", clear_on_submit=True):
        nama_makanan = st.text_input("Nama makanan")
        kalori = st.number_input("Kalori per porsi (kkal)", min_value=0.0, value=0.0, step=5.0)
        porsi = st.number_input("Jumlah porsi", min_value=0.1, value=1.0, step=0.5)
        tambah = st.form_submit_button("Tambah makanan")
    if tambah:
        valid, pesan = validasi_makanan(nama_makanan, kalori, porsi)
        if valid:
            st.session_state.catatan_makan.tambah_makanan(
                nama_makanan.strip(), kalori, porsi
            )
            st.success("Makanan berhasil dicatat.")
        else:
            st.error(pesan)

    st.divider()
    st.subheader("Pencatat air minum")
    with st.form("form_air", clear_on_submit=True):
        volume_air = st.number_input(
            "Volume air yang diminum (ml)", min_value=1.0,
            max_value=10000.0, value=250.0, step=50.0
        )
        tambah_air = st.form_submit_button("Catat air")
    if tambah_air:
        valid, pesan = validasi_volume_air(volume_air)
        if valid:
            st.session_state.air_diminum += float(volume_air)
            st.success(f"{volume_air:,.0f} ml berhasil dicatat.")
        else:
            st.error(pesan)

    st.metric("Total air tercatat", f"{st.session_state.air_diminum:,.0f} ml")
    if st.button("Reset catatan air"):
        st.session_state.air_diminum = 0.0
        st.rerun()

    st.divider()
    st.subheader("Daftar makanan")
    daftar = st.session_state.catatan_makan.ambil_semua()
    if daftar:
        for i, item in enumerate(daftar):
            kiri, kanan = st.columns([5, 1])
            kiri.write(
                f"**{item['nama']}** — {item['porsi']:g} porsi · "
                f"{item['total_kalori']:,.0f} kkal"
            )
            if kanan.button("Hapus", key=f"hapus_{i}"):
                st.session_state.catatan_makan.hapus_makanan(i)
                st.rerun()
        st.write(f"**Total kalori tercatat: {st.session_state.catatan_makan.total_kalori():,.0f} kkal**")
    else:
        st.info("Belum ada makanan yang dicatat.")

with tab_ringkasan:
    st.subheader("Ringkasan harian")
    daftar = st.session_state.catatan_makan.ambil_semua()
    total_kalori = st.session_state.catatan_makan.total_kalori()
    kebutuhan_kalori = None
    kebutuhan_air = None
    if profil:
        kebutuhan_air = profil.hitung_kebutuhan_air()
        if profil.usia >= 18:
            kebutuhan_kalori = profil.hitung_tdee()

    ringkasan = ringkasan_harian(
        daftar,
        kebutuhan_kalori=kebutuhan_kalori,
        kebutuhan_air=kebutuhan_air,
        air_diminum=st.session_state.air_diminum,
    )

    a, b = st.columns(2)
    a.metric("Total kalori makanan tercatat", f"{total_kalori:,.0f} kkal")
    b.metric("Air yang tercatat", f"{st.session_state.air_diminum:,.0f} ml")

    st.write(f"**Status perbandingan kalori:** {ringkasan['status_kalori']}")
    if ringkasan["selisih_kalori"] is not None:
        st.write(
            f"Selisih terhadap estimasi kebutuhan: "
            f"{ringkasan['selisih_kalori']:,.0f} kkal"
        )
        st.caption(
            "Perbandingan ini hanya ringkasan data yang dimasukkan, bukan penilaian "
            "apakah seseorang harus menambah atau mengurangi makan."
        )
    else:
        st.info("Masukkan profil dewasa untuk menampilkan estimasi pembanding kalori.")

    if kebutuhan_air is not None:
        st.write(
            f"Air tercatat: {ringkasan['air_diminum']:,.0f} ml dari "
            f"estimasi referensi {kebutuhan_air:,.0f} ml."
        )
        st.progress(min(ringkasan["persentase_air"] / 100, 1.0))
        st.caption(
            "Persentase ini membandingkan catatan air dengan estimasi sederhana; "
            "bukan aturan konsumsi wajib."
        )
    else:
        st.info("Gunakan profil untuk melihat perbandingan catatan air.")

st.divider()
st.caption(
    "Catatan: Aplikasi ini dibuat untuk pembelajaran dan pencatatan sederhana. "
    "Hasil perhitungan bukan diagnosis atau nasihat medis."
)
