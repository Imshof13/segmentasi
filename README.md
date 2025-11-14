# Background Remover - Aplikasi Segmentasi Gambar

Aplikasi web untuk menghapus background dari gambar menggunakan teknologi segmentasi citra dengan Python dan Flask.

## Fitur

- ✅ Upload gambar dengan drag & drop atau klik
- ✅ Menghapus background secara otomatis
- ✅ Preview gambar asli dan hasil
- ✅ Download hasil gambar tanpa background
- ✅ UI modern dan responsif
- ✅ Mendukung format: PNG, JPG, JPEG, WEBP

## Instalasi

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Jalankan aplikasi:**
```bash
python app.py
```

3. **Buka browser dan akses:**
```
http://localhost:5000
```

## Struktur Proyek

```
background_remover/
├── app.py                 # Backend Flask
├── requirements.txt       # Dependencies Python
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── style.css         # Styling CSS
│   ├── uploads/          # Folder untuk gambar yang diupload
│   └── results/          # Folder untuk hasil pemrosesan
└── README.md
```

## Teknologi yang Digunakan

- **Flask**: Web framework Python
- **rembg**: Library untuk menghapus background menggunakan AI
- **Pillow**: Manipulasi gambar
- **HTML/CSS/JavaScript**: Frontend

## Cara Menggunakan

1. Buka aplikasi di browser
2. Pilih atau seret gambar ke area upload
3. Tunggu proses selesai (beberapa detik)
4. Lihat hasil gambar tanpa background
5. Klik "Download Hasil" untuk menyimpan gambar

## Catatan

- Ukuran file maksimal: 16MB
- Format yang didukung: PNG, JPG, JPEG, WEBP
- Hasil akan disimpan dalam format PNG dengan transparansi


