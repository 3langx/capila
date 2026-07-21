import streamlit as st
import os
import random
import time

# ============================================================
# 💕 KARTU UCAPAN ULANG TAHUN + GAME TEBAK GAMBAR 💕
# Edit bagian "KONFIGURASI" di bawah sesuai keinginanmu!
# ============================================================

# ---------------- KONFIGURASI ----------------
NAMA_KESAYANGAN = "capila imup"                     # Ganti dengan nama panggilan/nama dia
DARI = "elang tampan"                                    # Ganti dengan namamu

PESAN_UTAMA = f"""

Cuma mau bilang Selamat ulang tahun capila imup itu aja sih.

Semoga tahun ini membawa lebih banyak kegilaan, kesehatan ,kegengsteran
dan mimpi-mimpi yang jadi kenyataan buat kamu.

i lope u buub . 🥰
maaf gak bisa kasih apa apa

Dengan cinta,
{DARI}
"""


FILE_LAGU = "aueh.mp3"          # Taruh file lagu di folder yang sama dengan file ini
FOLDER_FOTO = "photos"          # Taruh foto-foto kamu di folder ini (di folder yang sama dengan file .py ini)

# --------------------------------------------------------------
# PILIHAN FOTO UNTUK KARTU GAME
# --------------------------------------------------------------
# Cara 1 (DISARANKAN): Sebutkan nama file foto secara spesifik di sini.
# Ini memastikan foto yang dipakai persis foto pilihanmu, bukan asal urut.
# Taruh file-file ini di dalam folder "photos".
# Contoh:
# NAMA_FOTO = ["kita_di_pantai.jpg", "ulang_tahun_tahun_lalu.png", "liburan_bali.jpg", "makan_malam.jpg"]
NAMA_FOTO = [
     "foto1.jpeg",
     "foto2.jpeg",
     "foto3.jpeg",
     "foto4.jpeg",
     "foto5.jpeg",
     "foto6.jpeg",
]

# Cara 2 (OTOMATIS): Kalau NAMA_FOTO dikosongkan (list kosong di atas),
# aplikasi akan otomatis memakai semua foto yang ada di folder "photos"
# (diurutkan berdasarkan nama file), sebanyak JUMLAH_PASANGAN foto pertama.
JUMLAH_PASANGAN = 6              # Jumlah pasangan kartu (4 pasang = 8 kartu / grid 4x2)

# Emoji cadangan, dipakai HANYA kalau foto belum ditemukan/tidak lengkap
EMOJI_CADANGAN = ["💗", "💕", "💖", "💓", "💘", "💝", "😍", "🌹"]

# ---------------- KODE APLIKASI (tidak perlu diubah) ----------------

st.set_page_config(page_title=f"Untuk {NAMA_KESAYANGAN} 💕", page_icon="🎂", layout="centered")

st.markdown(
    """
    <style>
    @keyframes gradientShift {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    .stApp {
        background: linear-gradient(-45deg, #ffd6e8, #fff0f5, #ffe6cc, #ffc2dd);
        background-size: 400% 400%;
        animation: gradientShift 12s ease infinite;
    }
    .heart {
        position: fixed;
        bottom: -50px;
        font-size: 24px;
        opacity: 0.7;
        animation: floatUp linear infinite;
        z-index: 0;
        pointer-events: none;
    }
    @keyframes floatUp {
        0% {transform: translateY(0) rotate(0deg); opacity: 0;}
        10% {opacity: 0.8;}
        100% {transform: translateY(-110vh) rotate(360deg); opacity: 0;}
    }
    @keyframes fadeInUp {
        from {opacity: 0; transform: translateY(25px);}
        to {opacity: 1; transform: translateY(0);}
    }
    @keyframes glow {
        0%, 100% {text-shadow: 0 0 10px #ff9ec4, 0 0 20px #ff9ec4;}
        50% {text-shadow: 0 0 20px #ff5c9a, 0 0 35px #ff5c9a;}
    }
    @keyframes pulse {
        0%, 100% {transform: scale(1);}
        50% {transform: scale(1.05);}
    }
    .judul-utama {
        text-align: center;
        color: #d6336c;
        animation: fadeInUp 1s ease-out, glow 2.5s ease-in-out infinite;
        font-weight: 800;
        position: relative;
        z-index: 1;
    }
    .subjudul {
        text-align: center;
        color: #d6336c;
        font-size: 18px;
        animation: fadeInUp 1.3s ease-out;
        position: relative;
        z-index: 1;
    }
    .kartu {
        background: rgba(255, 255, 255, 0.85);
        border-radius: 24px;
        padding: 35px;
        box-shadow: 0 8px 32px rgba(255, 107, 157, 0.35);
        border: 2px solid #ffc2dd;
        color: #d6336c;
        font-size: 19px;
        line-height: 1.8;
        animation: fadeInUp 1.6s ease-out;
        position: relative;
        z-index: 1;
    }
    div.stButton > button {
        border-radius: 25px;
        border: none;
        background: linear-gradient(90deg, #ff6b9d, #ff8fab, #ff6b9d);
        background-size: 200% auto;
        color: white !important;
        padding: 12px 36px;
        font-weight: 700;
        font-size: 18px;
        box-shadow: 0 4px 15px rgba(255, 107, 157, 0.5);
        transition: all 0.3s ease;
        animation: pulse 2s ease-in-out infinite;
    }
    div.stButton > button:hover {
        background-position: right center;
        transform: scale(1.08);
        box-shadow: 0 6px 20px rgba(255, 71, 133, 0.6);
        color: white !important;
    }
    /* Tombol kartu game dibuat kotak & rapi, tanpa animasi pulse */
    .grid-kartu div.stButton > button {
        animation: none;
        width: 100%;
        aspect-ratio: 1 / 1;
        font-size: 40px;
        background: linear-gradient(135deg, #ff9ec4, #ff6b9d);
    }
    </style>

    <div class="heart" style="left: 5%; animation-duration: 9s; animation-delay: 0s;">💗</div>
    <div class="heart" style="left: 15%; animation-duration: 7s; animation-delay: 1s;">💕</div>
    <div class="heart" style="left: 30%; animation-duration: 10s; animation-delay: 2s;">💖</div>
    <div class="heart" style="left: 50%; animation-duration: 8s; animation-delay: 0.5s;">💓</div>
    <div class="heart" style="left: 65%; animation-duration: 11s; animation-delay: 1.5s;">💗</div>
    <div class="heart" style="left: 80%; animation-duration: 9s; animation-delay: 3s;">💕</div>
    <div class="heart" style="left: 90%; animation-duration: 7.5s; animation-delay: 2.5s;">💖</div>
    """,
    unsafe_allow_html=True,
)

# ---------------- SIAPKAN ISI KARTU GAME ----------------

def siapkan_kartu():
    isi = None
    tipe = "emoji"
    peringatan = None

    # Cara 1: pakai daftar nama foto spesifik (NAMA_FOTO)
    daftar_nama = [n for n in NAMA_FOTO if n.strip()]
    if daftar_nama:
        path_valid = []
        path_hilang = []
        for nama in daftar_nama:
            p = os.path.join(FOLDER_FOTO, nama)
            if os.path.isfile(p):
                path_valid.append(p)
            else:
                path_hilang.append(nama)
        if path_hilang:
            peringatan = (
                "Beberapa file di NAMA_FOTO tidak ditemukan di folder '"
                + FOLDER_FOTO + "': " + ", ".join(path_hilang)
                + ". Menggunakan emoji sebagai gantinya sampai foto dilengkapi."
            )
        elif len(path_valid) >= 1:
            isi = path_valid
            tipe = "gambar"

    # Cara 2: kalau NAMA_FOTO kosong, ambil otomatis dari folder photos
    if isi is None and not daftar_nama and os.path.isdir(FOLDER_FOTO):
        file_foto = [
            os.path.join(FOLDER_FOTO, f) for f in sorted(os.listdir(FOLDER_FOTO))
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        ]
        if len(file_foto) >= JUMLAH_PASANGAN:
            isi = file_foto[:JUMLAH_PASANGAN]
            tipe = "gambar"
        elif len(file_foto) > 0:
            peringatan = (
                f"Folder '{FOLDER_FOTO}' cuma berisi {len(file_foto)} foto, "
                f"minimal butuh {JUMLAH_PASANGAN}. Menggunakan emoji sebagai gantinya."
            )

    if isi is None:
        isi = EMOJI_CADANGAN[:JUMLAH_PASANGAN]
        tipe = "emoji"

    if peringatan and "peringatan_foto" not in st.session_state:
        st.session_state.peringatan_foto = peringatan

    pasangan = isi + isi  # tiap isi muncul 2x
    ids = list(range(len(isi))) * 2
    kartu = list(zip(ids, pasangan))
    random.shuffle(kartu)
    return kartu, tipe

if "kartu" not in st.session_state:
    kartu, tipe_kartu = siapkan_kartu()
    st.session_state.kartu = kartu
    st.session_state.tipe_kartu = tipe_kartu
    st.session_state.terbuka = [False] * len(kartu)
    st.session_state.cocok = [False] * len(kartu)
    st.session_state.pilihan = []
    st.session_state.mulai_game = False
    st.session_state.game_selesai = False
    st.session_state.dibuka = False

if st.session_state.get("peringatan_foto"):
    st.warning(st.session_state.peringatan_foto)

# ---------------- LAYAR 1: INTRO GAME ----------------
if not st.session_state.mulai_game:
    st.markdown("<h1 class='judul-utama'>Usaha dulu ya bub</h1>", unsafe_allow_html=True)
    st.markdown(
        f"<p class='subjudul'>biar agak kepake otaknya</p>",
        unsafe_allow_html=True,
    )
    st.write("")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🃏 gass mulai"):
            st.session_state.mulai_game = True
            st.rerun()

# ---------------- LAYAR 2: GAME KARTU MEMORI ----------------
elif not st.session_state.game_selesai:
    st.markdown("<h2 class='judul-utama'>🃏 Cocokin yahhhh!</h2>", unsafe_allow_html=True)

    jumlah_cocok = sum(st.session_state.cocok) // 2
    total_pasangan = len(st.session_state.kartu) // 2
    st.markdown(
        f"<p class='subjudul'>Pasangan ditemukan: {jumlah_cocok} / {total_pasangan}</p>",
        unsafe_allow_html=True,
    )

    st.markdown("<div class='grid-kartu'>", unsafe_allow_html=True)
    jumlah_kolom = 4
    baris = [st.session_state.kartu[i:i + jumlah_kolom] for i in range(0, len(st.session_state.kartu), jumlah_kolom)]

    indeks_global = 0
    for baris_kartu in baris:
        kolom = st.columns(jumlah_kolom)
        for k in kolom:
            if indeks_global >= len(st.session_state.kartu):
                break
            i = indeks_global
            id_pasangan, isi = st.session_state.kartu[i]
            with k:
                if st.session_state.cocok[i] or st.session_state.terbuka[i]:
                    if st.session_state.tipe_kartu == "gambar":
                        st.image(isi, use_container_width=True)
                    else:
                        st.markdown(
                            f"<div style='text-align:center; font-size:48px;'>{isi}</div>",
                            unsafe_allow_html=True,
                        )
                else:
                    if st.button("❓", key=f"kartu_{i}"):
                        if len(st.session_state.pilihan) < 2 and i not in st.session_state.pilihan:
                            st.session_state.pilihan.append(i)
                            st.session_state.terbuka[i] = True
                            st.rerun()
            indeks_global += 1
    st.markdown("</div>", unsafe_allow_html=True)

    # Cek dua kartu yang sedang dipilih
    if len(st.session_state.pilihan) == 2:
        i, j = st.session_state.pilihan
        id_i, _ = st.session_state.kartu[i]
        id_j, _ = st.session_state.kartu[j]
        if id_i == id_j:
            st.session_state.cocok[i] = True
            st.session_state.cocok[j] = True
            st.session_state.pilihan = []
            if sum(st.session_state.cocok) == len(st.session_state.cocok):
                st.session_state.game_selesai = True
            st.rerun()
        else:
            time.sleep(0.9)
            st.session_state.terbuka[i] = False
            st.session_state.terbuka[j] = False
            st.session_state.pilihan = []
            st.rerun()

# ---------------- LAYAR 3: GAME SELESAI ----------------
elif not st.session_state.dibuka:
    st.balloons()
    st.markdown("<h1 class='judul-utama'>🥳 yeayyyy Berhasil! 🥳</h1>", unsafe_allow_html=True)
    st.markdown(
        f"<p class='subjudul'>karena agak terbukti ingatannya sekarang boleh dehh buka</p>",
        unsafe_allow_html=True,
    )
    st.write("")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🎈 Buka dongs"):
            st.session_state.dibuka = True
            st.rerun()

# ---------------- LAYAR 4: UCAPAN ULANG TAHUN ----------------
else:
    st.balloons()
    st.markdown(f"<h1 class='judul-utama'>🎉 Selamat Ulang Tahun {NAMA_KESAYANGAN}! 🎉</h1>", unsafe_allow_html=True)
    st.markdown(f"<div class='kartu'>{PESAN_UTAMA.replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)

    st.write("")
    
    try:
        st.audio(FILE_LAGU, format="audio/mp3", autoplay=True)
    except Exception:
        st.info(f"Taruh file lagu bernama '{FILE_LAGU}' di folder yang sama dengan file ini supaya musiknya bisa diputar.")

    st.write("")
    st.snow()

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("💌 Lihat Ucapan Lagi"):
            st.session_state.dibuka = False
            st.rerun()