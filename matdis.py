import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

# ==========================================
# 1. PENGATURAN DATA
# ==========================================

FILE_RIWAYAT = "riwayat.json"
riwayat = []


# ==========================================
# 2. MEMUAT RIWAYAT
# ==========================================

def muat_riwayat():
    global riwayat

    if os.path.exists(FILE_RIWAYAT):
        try:
            with open(FILE_RIWAYAT, "r", encoding="utf-8") as file:
                riwayat = json.load(file)

            if not isinstance(riwayat, list):
                riwayat = []

        except (json.JSONDecodeError, OSError):
            riwayat = []


# ==========================================
# 3. MENYIMPAN RIWAYAT
# ==========================================

def simpan_riwayat():
    try:
        with open(FILE_RIWAYAT, "w", encoding="utf-8") as file:
            json.dump(
                riwayat,
                file,
                indent=4,
                ensure_ascii=True
            )
        return True

    except OSError:
        messagebox.showerror(
            "Kesalahan",
            "Riwayat gagal disimpan!"
        )
        return False


# ==========================================
# 4. ALGORITMA CAESAR CIPHER ASCII
# ==========================================

def caesar_cipher(pesan, kunci, mode):

    hasil = ""

    for karakter in pesan:

        kode_ascii = ord(karakter)

        # Hanya menggeser ASCII yang dapat dicetak
        if 32 <= kode_ascii <= 126:

            if mode == "Enkripsi":
                kode_baru = (
                    (kode_ascii - 32 + kunci) % 95
                ) + 32

            else:
                kode_baru = (
                    (kode_ascii - 32 - kunci) % 95
                ) + 32

            hasil += chr(kode_baru)

        else:
            # Karakter di luar rentang tetap dipertahankan
            hasil += karakter

    return hasil


# ==========================================
# 5. MENAMPILKAN HASIL
# ==========================================

def tampilkan_hasil(hasil):

    output_hasil.config(state="normal")
    output_hasil.delete("1.0", tk.END)
    output_hasil.insert("1.0", hasil)
    output_hasil.config(state="disabled")


# ==========================================
# 6. PROSES ENKRIPSI DAN DEKRIPSI
# ==========================================

def proses(mode):

    pesan = input_pesan.get("1.0", "end-1c")
    kunci = input_kunci.get().strip()

    if not pesan or not kunci:
        messagebox.showwarning(
            "Peringatan",
            "Pesan dan kunci harus diisi!"
        )
        return

    try:
        nilai_kunci = int(kunci)

        if not 0 <= nilai_kunci <= 94:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Kesalahan",
            "Kunci harus berupa angka 0 sampai 94!"
        )
        return

    # Memproses Caesar Cipher
    hasil = caesar_cipher(
        pesan,
        nilai_kunci,
        mode
    )

    tampilkan_hasil(hasil)

    # Menambahkan data riwayat
    data_baru = {
        "waktu": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),
        "algoritma": "Caesar Cipher ASCII",
        "mode": mode,
        "pesan": pesan,
        "kunci": nilai_kunci,
        "hasil": hasil
    }

    riwayat.append(data_baru)

    if simpan_riwayat():
        tampilkan_riwayat()


# ==========================================
# 7. MENAMPILKAN TABEL RIWAYAT
# ==========================================

def tampilkan_riwayat():

    for item in tabel_riwayat.get_children():
        tabel_riwayat.delete(item)

    for nomor, data in enumerate(
        reversed(riwayat), start=1
    ):

        tabel_riwayat.insert(
            "",
            tk.END,
            values=(
                nomor,
                data["waktu"],
                data["mode"],
                data["pesan"],
                data["hasil"]
            )
        )


# ==========================================
# 8. MELIHAT DETAIL RIWAYAT
# ==========================================

def detail_riwayat(event):

    pilihan = tabel_riwayat.selection()

    if not pilihan:
        return

    item = tabel_riwayat.item(pilihan[0])
    nomor = int(item["values"][0])

    data = riwayat[-nomor]

    messagebox.showinfo(
        "Detail Riwayat",
        f"Waktu: {data['waktu']}\n"
        f"Algoritma: {data['algoritma']}\n"
        f"Proses: {data['mode']}\n"
        f"Kunci: {data['kunci']}\n\n"
        f"Pesan:\n{data['pesan']}\n\n"
        f"Hasil:\n{data['hasil']}"
    )


# ==========================================
# 9. MEMBERSIHKAN INPUT
# ==========================================

def bersihkan_input():

    input_pesan.delete("1.0", tk.END)
    input_kunci.delete(0, tk.END)

    tampilkan_hasil("")


# ==========================================
# 10. MENGHAPUS RIWAYAT
# ==========================================

def hapus_riwayat():

    global riwayat

    if not riwayat:
        messagebox.showinfo(
            "Informasi",
            "Belum ada riwayat."
        )
        return

    konfirmasi = messagebox.askyesno(
        "Konfirmasi",
        "Hapus seluruh riwayat?"
    )

    if konfirmasi:

        riwayat = []

        if simpan_riwayat():
            tampilkan_riwayat()

            messagebox.showinfo(
                "Berhasil",
                "Riwayat berhasil dihapus."
            )


# ==========================================
# 11. MEMBUAT JENDELA UTAMA
# ==========================================

root = tk.Tk()

root.title("Caesar Cipher ASCII")
root.geometry("1000x700")
root.minsize(800, 600)
root.configure(bg="#f0f2f5")


# ==========================================
# 12. JUDUL APLIKASI
# ==========================================

judul = tk.Label(
    root,
    text="CAESAR CIPHER ASCII",
    font=("Arial", 22, "bold"),
    bg="#f0f2f5",
    fg="#1e3a8a"
)

judul.pack(pady=15)

subjudul = tk.Label(
    root,
    text="Enkripsi dan Dekripsi Menggunakan Kode ASCII",
    font=("Arial", 11),
    bg="#f0f2f5"
)

subjudul.pack()


# ==========================================
# 13. FRAME INPUT
# ==========================================

frame_input = tk.LabelFrame(
    root,
    text="Input Kriptografi",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=10
)

frame_input.pack(
    fill="x",
    padx=20,
    pady=15
)


# Input pesan

tk.Label(
    frame_input,
    text="Masukkan Pesan:"
).grid(row=0, column=0, sticky="nw", pady=10)

input_pesan = tk.Text(
    frame_input,
    height=5,
    width=70,
    wrap="word"
)

input_pesan.grid(
    row=0,
    column=1,
    padx=10,
    pady=10
)


# Input kunci

tk.Label(
    frame_input,
    text="Masukkan Kunci (0-94):"
).grid(row=1, column=0, sticky="w", pady=5)

input_kunci = tk.Entry(
    frame_input,
    width=35
)

input_kunci.grid(
    row=1,
    column=1,
    sticky="w",
    padx=10
)


# ==========================================
# 14. TOMBOL PROSES
# ==========================================

frame_tombol = tk.Frame(root, bg="#f0f2f5")
frame_tombol.pack(pady=10)


tk.Button(
    frame_tombol,
    text="ENKRIPSI",
    command=lambda: proses("Enkripsi"),
    bg="#2563eb",
    fg="white",
    width=18,
    pady=7
).grid(row=0, column=0, padx=5)


tk.Button(
    frame_tombol,
    text="DEKRIPSI",
    command=lambda: proses("Dekripsi"),
    bg="#16a34a",
    fg="white",
    width=18,
    pady=7
).grid(row=0, column=1, padx=5)


tk.Button(
    frame_tombol,
    text="BERSIHKAN",
    command=bersihkan_input,
    bg="#64748b",
    fg="white",
    width=18,
    pady=7
).grid(row=0, column=2, padx=5)


# ==========================================
# 15. FRAME HASIL
# ==========================================

frame_hasil = tk.LabelFrame(
    root,
    text="Hasil Enkripsi / Dekripsi",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=10
)

frame_hasil.pack(
    fill="x",
    padx=20,
    pady=5
)

output_hasil = tk.Text(
    frame_hasil,
    height=3,
    width=100,
    state="disabled",
    wrap="word"
)

output_hasil.pack(fill="x")


# ==========================================
# 16. FRAME RIWAYAT
# ==========================================

frame_riwayat = tk.LabelFrame(
    root,
    text="Riwayat Enkripsi dan Dekripsi",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=10
)

frame_riwayat.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


kolom = (
    "No",
    "Waktu",
    "Proses",
    "Pesan",
    "Hasil"
)

tabel_riwayat = ttk.Treeview(
    frame_riwayat,
    columns=kolom,
    show="headings",
    height=8
)


for col in kolom:
    tabel_riwayat.heading(col, text=col)
    tabel_riwayat.column(
        col,
        width=150,
        anchor="center"
    )


tabel_riwayat.column("No", width=40)
tabel_riwayat.column("Waktu", width=145)
tabel_riwayat.column("Pesan", width=250)
tabel_riwayat.column("Hasil", width=250)


scrollbar = ttk.Scrollbar(
    frame_riwayat,
    orient="vertical",
    command=tabel_riwayat.yview
)

tabel_riwayat.configure(
    yscrollcommand=scrollbar.set
)

tabel_riwayat.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)

tabel_riwayat.bind(
    "<Double-1>",
    detail_riwayat
)


# ==========================================
# 17. TOMBOL HAPUS RIWAYAT
# ==========================================

tk.Button(
    root,
    text="HAPUS SELURUH RIWAYAT",
    command=hapus_riwayat,
    bg="#dc2626",
    fg="white",
    font=("Arial", 10, "bold"),
    pady=7
).pack(pady=10)


# ==========================================
# 18. MENJALANKAN APLIKASI
# ==========================================

muat_riwayat()
tampilkan_riwayat()

root.mainloop()
