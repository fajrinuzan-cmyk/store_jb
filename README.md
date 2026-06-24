# MarketDaerah 🛒

Platform jual beli berbasis wilayah untuk masyarakat daerah.

## Cara Menjalankan

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Migrasi database
```bash
python manage.py migrate
```

### 3. Buat akun admin (opsional)
```bash
python manage.py createsuperuser
```

### 4. Jalankan server
```bash
python manage.py runserver
```

Buka browser: **http://127.0.0.1:8000**

Admin panel: **http://127.0.0.1:8000/admin**

---

## Fitur yang Sudah Ada

- ✅ Registrasi & Login pengguna
- ✅ Upload/Edit/Hapus produk dengan foto
- ✅ Pencarian & Filter (kategori, daerah, kondisi, harga, urutan)
- ✅ Sistem Grup Daerah (14 daerah Lampung)
- ✅ Chat internal antar pengguna
- ✅ Redirect ke WhatsApp penjual
- ✅ Simpan Favorit
- ✅ Rating & Ulasan penjual
- ✅ Laporan produk
- ✅ Profil pengguna lengkap
- ✅ Admin panel Django

## Struktur Project

```
marketdaerah/
├── manage.py
├── requirements.txt
├── db.sqlite3          (dibuat otomatis)
├── media/              (foto upload)
├── static/css/style.css
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── cari.html
│   ├── detail_produk.html
│   ├── jual_barang.html
│   ├── profil.html
│   ├── chat.html
│   ├── chat_list.html
│   ├── favorit.html
│   ├── grup_daerah.html
│   ├── login.html
│   ├── register.html
│   └── edit_profil.html
├── marketdaerah/       (konfigurasi utama)
│   ├── settings.py
│   └── urls.py
└── toko/               (app utama)
    ├── models.py       (User, Produk, Chat, Rating, Favorit, Laporan)
    ├── views.py
    ├── forms.py
    ├── urls.py
    └── admin.py
```

## Teknologi

- **Backend**: Django 4.2 (Python)
- **Database**: SQLite (bisa diganti MySQL/PostgreSQL)
- **Frontend**: HTML + CSS + JavaScript (vanilla)
- **Upload foto**: Pillow

## Pengembangan Selanjutnya

- [ ] Notifikasi real-time (Django Channels)
- [ ] Maps lokasi penjual (Google Maps API)
- [ ] Sistem pembayaran online (Midtrans/DOKU)
- [ ] Verifikasi nomor HP
- [ ] Aplikasi Android (Django REST + React Native)
