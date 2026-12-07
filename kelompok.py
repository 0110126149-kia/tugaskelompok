import streamlit as st
import pandas as pd
from datetime import date

# 1. Konfigurasi Aplikasi

st.set_page_config(
    page_title="Menu Sehat Anak Kos",
    page_icon="🥗",
    layout="wide"
)

st.title("‧₊˚ ⋅ 𓐐 Pantau Kalori dan Menu Sehat Anak Kost 𓎩 ‧₊˚ ⋅")
st.write("Aplikasi pemantauan kalori dan rekomendasi menu sehat dan hemat.")

# 2. Session State

if "profil" not in st.session_state:
    st.session_state.profil = {}

if "kalori_harian" not in st.session_state:
    st.session_state.kalori_harian = 0

if "riwayat_makanan" not in st.session_state:
    st.session_state.riwayat_makanan = []

# 3. Function

def hitung_total(data, tanggal_pilih=None):
    total = 0

    for makanan in data:
        if tanggal_pilih is None or makanan["tanggal"] == tanggal_pilih:
            total += makanan["kalori"]

    return total

# 4. Navigasi Halaman

with st.sidebar:
    st.header("Menu & Halaman")

    halaman = st.selectbox(
        "Lagi cari halaman apa? 🍵",
        [
            "🥗 Profil & Kebutuhan Kalori",
            "🛒 Rekomendasi Menu Sehat & Hemat",
            "🥬 Pemantauan & Pencatatan Kalori Harian",
            "🥢 Dashboard dan Evaluasi Kesehatan",
        ]
    )

# Halaman 1 - Bagian Kia

if halaman == "🥗 Profil & Kebutuhan Kalori":

    st.subheader("🍳 Profil dan Kebutuhan Kalori")

    nama = st.text_input("Nama")

    col1, col2 = st.columns(2)

    with col1:
        usia = st.number_input(
            "Usia (tahun)", 15, 80, 19
        )

        berat = st.number_input(
            "Berat Badan (kg)", 20, 250, 45
        )

    with col2:
        tinggi = st.number_input(
            "Tinggi Badan (cm)", 100, 250, 160
        )

        gender = st.radio(
            "Jenis Kelamin",
            ["Perempuan", "Laki-Laki"]
        )

    aktivitas = st.selectbox(
        "Tingkat Aktivitas",
        [
            "Jarang Olahraga",
            "Aktivitas Ringan (1-3x/minggu)",
            "Aktivitas Sedang (3-5x/minggu)",
            "Aktivitas Berat (6-7x/minggu)"
        ]
    )

    if st.button("Hitung BMI & Kalori"):

        if nama.strip() == "":
            st.warning("Silakan isi nama terlebih dahulu ˙◠˙")

        else:

            # Menghitung BMI
            tinggi_badan = tinggi / 100
            bmi = berat / (tinggi_badan ** 2)

            if bmi < 18.5:
                status = "Berat Badan Kurang"
            elif bmi < 25:
                status = "Berat Badan Normal"
            elif bmi < 30:
                status = "Berat Badan Berlebih"
            else:
                status = "Obesitas"

            # Menghitung BMR
            if gender == "Laki-Laki":
                bmr = 10 * berat + 6.25 * tinggi - 5 * usia + 5
            else:
                bmr = 10 * berat + 6.25 * tinggi - 5 * usia - 161

            # Faktor aktivitas
            if aktivitas == "Jarang Olahraga":
                faktor = 1.2
            elif aktivitas == "Aktivitas Ringan (1-3x/minggu)":
                faktor = 1.375
            elif aktivitas == "Aktivitas Sedang (3-5x/minggu)":
                faktor = 1.55
            else:
                faktor = 1.725

            kalori = round(bmr * faktor)

            # Menyimpan profil
            st.session_state.profil = {
                "nama": nama,
                "usia": usia,
                "berat": berat,
                "tinggi": tinggi,
                "gender": gender,
                "aktivitas": aktivitas,
                "bmi": round(bmi, 1),
                "status": status
            }

            st.session_state.kalori_harian = kalori

            st.subheader("Hasil Perhitungan")

            col1, col2 = st.columns(2)

            col1.metric("BMI", round(bmi, 1))
            col2.metric("Kebutuhan Kalori", f"{kalori} kkal")

            st.write(f"Status BMI: **{status}**")

            if status == "Berat Badan Normal":
                st.success("*Keren! Tetap jaga pola makan enak & seimbang ya 🍒*")

            elif status == "Berat Badan Kurang":
                st.warning("*Yuk tambah camilan bergizi biar makin bertenaga 🧺*")

            else:
                st.info("*Pelan-pelan atur porsi dan gerak lebih aktif yuk 𓍢ִ໋🌷͙֒*")

            with st.expander("Detail Perhitungan"):
                st.write(f"BMR: {round(bmr)} kkal")
                st.write(f"Faktor aktivitas: {faktor}")
                st.markdown("Kebutuhan kalori = BMR × faktor aktivitas.")

    if st.session_state.profil:
        st.info("Profil berhasil disimpan dan dapat digunakan pada halaman lainnya.")

# HALAMAN 2 - BAGIAN HASAN
elif halaman == "🛒 Rekomendasi Menu Sehat & Hemat":

    st.header("🥗 Jadwal & Rekomendasi Menu Sehat (30 Hari)")
    st.write("Jadwal makan 30 hari siap pakai dengan estimasi harga wajar, plus kolom opsional harga asli saat mencatat.")

    if not st.session_state.profil:
        st.warning("Silakan lengkapi profil pada halaman 1 terlebih dahulu.")

    else:
        target = st.session_state.kalori_harian
        total_kalori_hari_ini = hitung_total(
            st.session_state.riwayat_makanan,
            str(date.today())
        )
        sisa_kalori = target - total_kalori_hari_ini

        col1, col2, col3 = st.columns(3)
        col1.metric("Target Kalori", f"{target} kkal")
        col2.metric("Kalori Hari Ini", f"{total_kalori_hari_ini} kkal")
        col3.metric("Sisa Kalori", f"{sisa_kalori} kkal")

        # Bank menu realistis (mudah dibeli langsung) & estimasi harga wajar
        bank_sarapan = [
            {"nama": "Nasi + Telur Dadar + Timun", "kalori": 380, "estimasi_harga": 10000},
            {"nama": "Roti Gandum + Telur Rebus", "kalori": 280, "estimasi_harga": 9000},
            {"nama": "Bubur Ayam (Tanpa Kerupuk Berlebih)", "kalori": 340, "estimasi_harga": 10000},
            {"nama": "Oatmeal + Pisang", "kalori": 260, "estimasi_harga": 8000},
            {"nama": "Lontong Sayur (Porsi Secukupnya)", "kalori": 360, "estimasi_harga": 10000},
        ]

        bank_siang = [
            {"nama": "Nasi + Ayam Suwir + Sayur Bening", "kalori": 480, "estimasi_harga": 16000},
            {"nama": "Nasi + Tempe Orek + Tahu Kukus + Sayur", "kalori": 430, "estimasi_harga": 12000},
            {"nama": "Nasi + Ikan Kembung + Lalapan + Sambal", "kalori": 450, "estimasi_harga": 15000},
            {"nama": "Nasi + Telur Balado + Tumis Kacang Panjang", "kalori": 440, "estimasi_harga": 13000},
            {"nama": "Nasi + Pepes Tahu/Ikan + Sayur Asem", "kalori": 410, "estimasi_harga": 14000},
        ]

        bank_malam = [
            {"nama": "Sup Sayur + Telur Ceplok + Kentang", "kalori": 290, "estimasi_harga": 11000},
            {"nama": "Nasi + Tempe Panggang + Tumis Sawi", "kalori": 370, "estimasi_harga": 11000},
            {"nama": "Nasi + Dada Ayam + Tumis Buncis", "kalori": 430, "estimasi_harga": 16000},
            {"nama": "Capcay Kuah + Telur + Nasi Sedikit", "kalori": 330, "estimasi_harga": 13000},
            {"nama": "Tahu Tempe Bacem + Sayur Bening + Nasi", "kalori": 390, "estimasi_harga": 12000},
        ]

        # Susun jadwal otomatis 30 hari (1 bulan)
        jadwal_30_hari = []
        for hari in range(1, 31):
            s = bank_sarapan[(hari - 1) % len(bank_sarapan)]
            ng = bank_siang[(hari - 1) % len(bank_siang)]
            ml = bank_malam[(hari - 1) % len(bank_malam)]

            jadwal_30_hari.append({
                "hari": hari,
                "sarapan": s,
                "siang": ng,
                "malam": ml,
                "total_kalori": s["kalori"] + ng["kalori"] + ml["kalori"],
                "total_estimasi": s["estimasi_harga"] + ng["estimasi_harga"] + ml["estimasi_harga"],
            })

        st.divider()

        # Pilih hari ke-1 s.d. 30 agar tidak perlu scroll panjang
        col_pilih, col_info = st.columns([1, 2])
        with col_pilih:
            hari_pilih = st.selectbox(
                "Pilih Jadwal Hari (1 Bulan)⋆˚࿔",
                options=list(range(1, 31)),
                format_func=lambda h: f"Hari ke-{h}"
            )

        data_hari = jadwal_30_hari[hari_pilih - 1]

        
        with col_info:
            st.info(
                f"**Jadwal Hari ke-{hari_pilih}** "
                f"• Total Kalori Paket: "
                f"**{data_hari['total_kalori']} kkal** "
                f"• Perkiraan Biaya: "
                f"**Rp {data_hari['total_estimasi']:,}**"
            )

        if data_hari["total_kalori"] < target:
            st.warning(
                "Total kalori dari tiga menu ini masih di bawah "
                "estimasi kebutuhan harian. Pertimbangkan camilan "
                "bergizi atau penyesuaian porsi sesuai kebutuhan⭑.ᐟ"
            )
        else:
            st.info(
                "Bandingkan total kalori menu dengan kebutuhan harian. "
                "Kebutuhan setiap orang dapat berbeda."
            )


        # Tampilkan 3 waktu makan berdampingan dalam 3 kolom
        paket_harian = [
            ("🌅 Sarapan", "sarapan", data_hari["sarapan"]),
            ("☀️ Makan Siang", "siang", data_hari["siang"]),
            ("🌙 Makan Malam", "malam", data_hari["malam"]),
        ]

        kol1, kol2, kol3 = st.columns(3)

        for kolom, (label_waktu, kode_waktu, item) in zip([kol1, kol2, kol3], paket_harian):
            with kolom:
                with st.container(border=True):
                    st.markdown(f"### {label_waktu}")
                    st.write(f"**{item['nama']}**")
                    st.write(f"Kalori: **{item['kalori']} kkal**")
                    st.write(f"Estimasi harga: **Rp {item['estimasi_harga']:,}**")

                    harga_asli = st.number_input(
                        "Harga asli dibeli (Rp, opsional)",
                        min_value=0,
                        max_value=200000,
                        value=0,
                        step=1000,
                        key=f"harga_{hari_pilih}_{kode_waktu}",
                        help="Kosongkan (0) jika ingin memakai estimasi harga."
                    )

                    if st.button("Catat ke Riwayat", key=f"catat_{hari_pilih}_{kode_waktu}"):
                        harga_final = harga_asli if harga_asli > 0 else item["estimasi_harga"]
                        status_harga = "Harga Asli" if harga_asli > 0 else "Estimasi"

                        st.session_state.riwayat_makanan.append({
                            "tanggal": str(date.today()),
                            "makanan": f"{item['nama']} ({label_waktu.split()[1]})",
                            "kalori": item["kalori"],
                            "porsi": 1,
                            "harga": harga_final,
                            "tipe_harga": status_harga
                        })
                        st.success(f"Tercatat! ({status_harga}: Rp {harga_final:,})")

        # Ringkasan catatan keuangan hari ini dari riwayat_makanan
        st.divider()
        st.subheader("🧾 Catatan Pengeluaran Makanan Hari Ini")

        catatan_hari_ini = [
            m for m in st.session_state.riwayat_makanan
            if m["tanggal"] == str(date.today()) and "harga" in m
        ]

        if catatan_hari_ini:
            total_pengeluaran = sum(m["harga"] for m in catatan_hari_ini)
            st.metric("Total Pengeluaran Tercatat Hari Ini", f"Rp {total_pengeluaran:,}")
            df_keuangan = pd.DataFrame(catatan_hari_ini)[["makanan", "kalori", "harga", "tipe_harga"]]
            st.dataframe(df_keuangan, use_container_width=True, hide_index=True)
        else:
            st.caption("Belum ada menu dengan catatan harga untuk hari ini ･ ༝ ･")

        # Expander agar halaman tetap ringkas tanpa perlu scroll berlebihan
        with st.expander("📅 Lihat Ringkasan Tabel Jadwal 30 Hari & Grafik Estimasi Harga"):
            df_jadwal = pd.DataFrame([
                {
                    "Hari": f"Hari ke-{d['hari']}",
                    "Sarapan": d["sarapan"]["nama"],
                    "Makan Siang": d["siang"]["nama"],
                    "Makan Malam": d["malam"]["nama"],
                    "Kalori (kkal)": d["total_kalori"],
                    "Estimasi Biaya (Rp)": d["total_estimasi"]
                }
                for d in jadwal_30_hari
            ])
            st.dataframe(df_jadwal, use_container_width=True, hide_index=True)
            st.bar_chart(df_jadwal, x="Hari", y="Estimasi Biaya (Rp)")

        st.caption("Catatan: Perkiraan harga dan kalori bersifat estimasi; harga asli di tiap daerah bisa berbeda.")

# HALAMAN 3 - BAGIAN ALMA
elif halaman == "🥬 Pemantauan & Pencatatan Kalori Harian":

    st.header("🍽️ Pemantauan dan Pencatatan Kalori Harian")

    if not st.session_state.profil:
        st.warning("Silakan lengkapi profil pada halaman 1 terlebih dahulu.")

    else:

        target = st.session_state.kalori_harian

        st.metric("Target Kalori Harian", f"{target} kkal 𖹭")

        st.subheader("Catat Makanan")
        st.write("Diluar rekomendasi")

        makanan = st.text_input("Nama Makanan")

        kalori = st.number_input(
            "Kalori per Porsi (kkal)",
            min_value=0,
            max_value=3000,
            value=250,
            step=10
        )

        porsi = st.slider(
            "Jumlah Porsi",
            1, 15, 1
        )

        if st.button("Catat Makanan 🍓"):

            if makanan.strip() == "":
                st.warning("Masukkan nama makanan terlebih dahulu.")

            elif kalori <= 0:
                st.warning("Kalori harus lebih dari 0.")

            else:

                st.session_state.riwayat_makanan.append({
                    "tanggal": str(date.today()),
                    "makanan": makanan.strip(),
                    "kalori": kalori * porsi,
                    "porsi": porsi
                })

                st.success("Makanan berhasil dicatat!")

        # Menghitung kalori hari ini
        total = hitung_total(
            st.session_state.riwayat_makanan,
            str(date.today())
        )

        sisa = target - total

        st.divider()
        st.subheader("📊 Ringkasan Kalori")

        col1, col2 = st.columns(2)

        col1.metric("Total Kalori Masuk", f"{total} kkal")
        col2.metric("Sisa Kalori", f"{sisa} kkal")

        if sisa > 0:
            st.info(f"Masih kurang {sisa} kkal ˙◠˙")

        elif sisa == 0:
            st.success("Konsumsi sudah sesuai target ˘³˘")

        else:
            st.warning(f"Melebihi target sebanyak {abs(sisa)} kkal ᵎᵎᵎᵎ")

        # Riwayat makanan
        st.subheader("🍱 Riwayat Makanan")

        if st.session_state.riwayat_makanan:

            df = pd.DataFrame(st.session_state.riwayat_makanan)

            st.dataframe(df, use_container_width=True, hide_index=True)

            st.subheader("📈 Grafik Konsumsi Kalori")

            st.bar_chart(
                df,
                x="makanan",
                y="kalori"
            )

        else:
            st.info("Belum ada makanan yang dicatat.")

# HALAMAN 4 - BAGIAN ASCHA
elif halaman == "🥢 Dashboard dan Evaluasi Kesehatan":

    st.header("📊 Dashboard dan Evaluasi Kesehatan")

    st.write("Pantau perkembangan konsumsi kalori dan pola makanmu!")

    if not st.session_state.profil:
        st.warning("Silakan lengkapi profil pada halaman 1 terlebih dahulu.")

    else:

        profil = st.session_state.profil
        target = st.session_state.kalori_harian

        # Mengambil data profil
        st.subheader("👤 Profil Pengguna")

        col1, col2, col3 = st.columns(3)

        col1.metric("Nama", profil["nama"])
        col2.metric("BMI", profil["bmi"])
        col3.metric("Target Kalori", f"{target} kkal")

        st.write(f"Status BMI: **{profil['status']}**")

        st.divider()

        st.subheader("📊 Ringkasan Konsumsi Kalori Hari Ini")

        total = hitung_total(
            st.session_state.riwayat_makanan,
            str(date.today())
        )

        sisa = target - total

        persentase = (total / target * 100) if target > 0 else 0

        col1, col2, col3 = st.columns(3)

        col1.metric("Target Kalori", f"{target} kkal")
        col2.metric("Total Kalori", f"{total} kkal")
        col3.metric("Sisa Kalori", f"{sisa} kkal")

        st.subheader("📈 Evaluasi Pemenuhan Kalori")

        st.write(f"Pemenuhan kalori: {persentase:.1f}%")

        st.progress(min(persentase / 100, 1.0))

        if total < target:
            st.info("Konsumsi kalori masih di bawah estimasi target ♡⸝⸝")

        elif total == target:
            st.success("Konsumsi kalori sudah sesuai estimasi target ˙𐃷˙")

        else:
            st.warning("Konsumsi kalori melebihi estimasi target ᵎᵎ")

        # Riwayat makanan
        st.divider()
        st.subheader("🍱 Riwayat Makanan")

        if st.session_state.riwayat_makanan:

            df = pd.DataFrame(st.session_state.riwayat_makanan)

            # Pastikan kolom opsional dari Bagian Hasan tetap rapi jika ada
            for col_opsional in ["harga", "tipe_harga"]:
                if col_opsional not in df.columns:
                    df[col_opsional] = "-"

            riwayat = df.rename(columns={
                "tanggal": "Tanggal",
                "makanan": "Nama Makanan",
                "kalori": "Kalori (kkal)",
                "porsi": "Jumlah Porsi",
                "harga": "Harga (Rp)",
                "tipe_harga": "Jenis Harga"
            })

            st.dataframe(
                riwayat,
                use_container_width=True,
                hide_index=True
            )

            # Grafik konsumsi harian
            st.subheader("📉 Grafik Konsumsi Kalori Harian")

            grafik = df.groupby("tanggal")["kalori"].sum()

            st.line_chart(grafik)

            # Ringkasan pola makan
            jumlah_makanan = len(df)
            jumlah_hari = df["tanggal"].nunique()

            rata_rata = grafik.mean()

            # Ringkasan pengeluaran jika ada data harga angka
            df_harga = df[pd.to_numeric(df["harga"], errors="coerce").notna()]
            if not df_harga.empty:
                total_pengeluaran_all = pd.to_numeric(df_harga["harga"]).sum()
                st.metric("Total Pengeluaran Makanan Tercatat", f"Rp {int(total_pengeluaran_all):,}")

        else:

            jumlah_makanan = 0
            jumlah_hari = 0
            rata_rata = 0

            st.info("Belum ada riwayat makanan yang dicatat.")

        # Ringkasan perkembangan
        st.divider()
        st.subheader("🌱 Ringkasan Perkembangan Pola Makan")

        col1, col2, col3 = st.columns(3)

        col1.metric("Jumlah Makanan", jumlah_makanan)
        col2.metric("Jumlah Hari", jumlah_hari)
        col3.metric("Rata-rata Kalori/Hari", f"{rata_rata:.0f} kkal")

        # Kesimpulan
        st.divider()
        st.subheader("📝 Kesimpulan")

        st.write(
            f"Halo, {profil['nama']}! "
            f"Hari ini kamu telah mengonsumsi {total} kkal "
            f"dari estimasi kebutuhan {target} kkal."
        )

        st.write(
            "Catat makanan secara rutin untuk membantu "
            "memantau perkembangan pola makan sehari-hari."
        )

        st.caption("Sistem Pemantauan Kalori dan Menu Sehat untuk Mahasiswa Kos 🏠︎")

        st.caption("Catatan: Data kalori merupakan estimasi, bukan diagnosis kesehatan.")