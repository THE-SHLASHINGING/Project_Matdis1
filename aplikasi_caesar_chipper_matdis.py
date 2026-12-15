import streamlit as st
import json
from datetime import datetime

# =====================================================
# 1. PENGATURAN APLIKASI
# =====================================================

st.set_page_config(
    page_title="Caesar Cipher ASCII",
    page_icon="🔐",
    layout="wide"
)

# Inisialisasi data sesi
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

if "hasil" not in st.session_state:
    st.session_state.hasil = ""

if "mode_terakhir" not in st.session_state:
    st.session_state.mode_terakhir = ""


# =====================================================
# 2. ALGORITMA CAESAR CIPHER ASCII
# =====================================================

def caesar_cipher(pesan, kunci, mode):
    hasil = ""

    for karakter in pesan:
        kode_ascii = ord(karakter)

        # Hanya menggeser printable ASCII (32 sampai 126)
        if 32 <= kode_ascii <= 126:
            if mode == "Enkripsi":
                kode_baru = ((kode_ascii - 32 + kunci) % 95) + 32
            else:
                kode_baru = ((kode_ascii - 32 - kunci) % 95) + 32

            hasil += chr(kode_baru)
        else:
            # Karakter di luar printable ASCII tetap dipertahankan
            hasil += karakter

    return hasil


# =====================================================
# 3. FUNGSI INPUT DAN RIWAYAT
# =====================================================

def bersihkan_input():
    st.session_state.pesan_input = ""
    st.session_state.kunci_input = 0
    st.session_state.hasil = ""
    st.session_state.mode_terakhir = ""


def proses(mode, pesan, kunci):
    if not pesan:
        st.warning("Pesan harus diisi terlebih dahulu.")
        return

    hasil = caesar_cipher(pesan, kunci, mode)

    st.session_state.hasil = hasil
    st.session_state.mode_terakhir = mode

    data_baru = {
        "waktu": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "algoritma": "Caesar Cipher ASCII",
        "mode": mode,
        "pesan": pesan,
        "kunci": kunci,
        "hasil": hasil
    }

    st.session_state.riwayat.append(data_baru)


# =====================================================
# 4. TAMPILAN JUDUL
# =====================================================

st.title("🔐 CAESAR CIPHER ASCII")
st.subheader("Enkripsi dan Dekripsi Menggunakan Kode ASCII")
st.caption(
    "Aplikasi kriptografi sederhana dengan metode Caesar Cipher "
    "menggunakan 95 karakter printable ASCII."
)

st.divider()


# =====================================================
# 5. FORM INPUT KRIPTOGRAFI
# =====================================================

st.header("📝 Input Kriptografi")

pesan = st.text_area(
    "Masukkan Pesan:",
    key="pesan_input",
    height=150,
    placeholder="Tuliskan pesan yang ingin dienkripsi atau didekripsi..."
)

kunci = st.number_input(
    "Masukkan Kunci (0–94):",
    min_value=0,
    max_value=94,
    step=1,
    key="kunci_input",
    help="Kunci menentukan jumlah pergeseran karakter ASCII."
)

col1, col2, col3 = st.columns(3)

with col1:
    tombol_enkripsi = st.button(
        "🔒 ENKRIPSI",
        type="primary",
        use_container_width=True
    )

with col2:
    tombol_dekripsi = st.button(
        "🔓 DEKRIPSI",
        type="secondary",
        use_container_width=True
    )

with col3:
    st.button(
        "🧹 BERSIHKAN",
        on_click=bersihkan_input,
        use_container_width=True
    )

if tombol_enkripsi:
    proses("Enkripsi", pesan, int(kunci))

if tombol_dekripsi:
    proses("Dekripsi", pesan, int(kunci))


# =====================================================
# 6. TAMPILAN HASIL
# =====================================================

st.divider()
st.header("📤 Hasil Enkripsi / Dekripsi")

if st.session_state.hasil:
    st.success(f"Proses {st.session_state.mode_terakhir} berhasil!")
    st.text_area(
        "Hasil:",
        value=st.session_state.hasil,
        height=120,
        disabled=True,
        key="area_hasil"
    )
    st.download_button(
        "⬇️ Unduh Hasil sebagai TXT",
        data=st.session_state.hasil,
        file_name="hasil_caesar_cipher.txt",
        mime="text/plain"
    )
else:
    st.info("Hasil enkripsi atau dekripsi akan ditampilkan di sini.")


# =====================================================
# 7. TAMPILAN RIWAYAT
# =====================================================

st.divider()
st.header("📚 Riwayat Enkripsi dan Dekripsi")

riwayat = st.session_state.riwayat

if riwayat:
    # Data terbaru ditampilkan paling atas
    data_tabel = []
    for nomor, data in enumerate(reversed(riwayat), start=1):
        data_tabel.append({
            "No": nomor,
            "Waktu": data["waktu"],
            "Proses": data["mode"],
            "Pesan": data["pesan"],
            "Kunci": data["kunci"],
            "Hasil": data["hasil"]
        })

    st.dataframe(
        data_tabel,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Detail Riwayat")
    for nomor, data in enumerate(reversed(riwayat), start=1):
        with st.expander(f"Riwayat {nomor} — {data['mode']} — {data['waktu']}"):
            st.write(f"**Algoritma:** {data['algoritma']}")
            st.write(f"**Proses:** {data['mode']}")
            st.write(f"**Kunci:** {data['kunci']}")
            st.text_area(
                "Pesan:",
                value=data["pesan"],
                height=80,
                disabled=True,
                key=f"detail_pesan_{nomor}"
            )
            st.text_area(
                "Hasil:",
                value=data["hasil"],
                height=80,
                disabled=True,
                key=f"detail_hasil_{nomor}"
            )

    # Unduh seluruh riwayat dalam format JSON
    json_riwayat = json.dumps(
        riwayat,
        indent=4,
        ensure_ascii=True
    )

    st.download_button(
        "⬇️ Unduh Riwayat (JSON)",
        data=json_riwayat,
        file_name="riwayat_caesar_cipher.json",
        mime="application/json"
    )

    st.subheader("Hapus Riwayat")
    konfirmasi = st.checkbox(
        "Saya yakin ingin menghapus seluruh riwayat pada sesi ini."
    )

    if st.button("🗑️ HAPUS SELURUH RIWAYAT", type="secondary"):
        if konfirmasi:
            st.session_state.riwayat = []
            st.success("Seluruh riwayat pada sesi ini berhasil dihapus.")
            st.rerun()
        else:
            st.warning("Centang konfirmasi terlebih dahulu.")
else:
    st.info("Belum ada riwayat enkripsi atau dekripsi.")


# =====================================================
# 8. INFORMASI ALGORITMA
# =====================================================

with st.expander("ℹ️ Informasi Algoritma Caesar Cipher ASCII"):
    st.markdown(
        """
        Aplikasi ini menggunakan **95 karakter printable ASCII**, yaitu
        karakter dengan kode desimal 32 sampai 126.

        **Rumus enkripsi:**

        `C = ((P - 32 + K) mod 95) + 32`

        **Rumus dekripsi:**

        `P = ((C - 32 - K) mod 95) + 32`

        Keterangan:
        - `P` = kode ASCII karakter asli.
        - `C` = kode ASCII karakter hasil.
        - `K` = nilai kunci pergeseran.
        - `mod 95` = menjaga hasil tetap berada pada rentang printable ASCII.

        Karakter di luar rentang printable ASCII, seperti baris baru,
        tidak digeser dan tetap dipertahankan.
        """
    )

st.caption("Caesar Cipher ASCII — Proyek Matematika Diskrit")
