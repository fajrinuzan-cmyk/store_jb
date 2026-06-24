from django.db import models
from django.contrib.auth.models import User

GAME_CHOICES = [
    ('Valorant', 'Valorant'),
    ('Dragon Nest Classic', 'Dragon Nest Classic'),
    ('Mobile Legends', 'Mobile Legends'),
]

KATEGORI_CHOICES = [
    ('Akun', 'Akun'),
    ('Diamond / Top Up', 'Diamond / Top Up'),
    ('Skin / Item', 'Skin / Item'),
    ('Boosting', 'Boosting'),
    ('Joki', 'Joki'),
    ('Bundle', 'Bundle'),
    ('Rare Account', 'Rare Account'),
    ('Currency', 'Currency'),
    ('Lainnya', 'Lainnya'),
]

KONDISI_CHOICES = [
    ('Baru', 'Baru'),
    ('Bekas', 'Bekas'),
]

STATUS_CHOICES = [
    ('ready', 'Ready'),
    ('sold', 'Sold'),
]


class ProfilPengguna(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profil')
    no_hp = models.CharField(max_length=20, blank=True)
    game_favorit = models.CharField(max_length=50, choices=GAME_CHOICES, default='Valorant')
    foto_profil = models.ImageField(upload_to='profil/', blank=True, null=True)
    bio = models.TextField(blank=True)
    total_rating = models.FloatField(default=0)
    jumlah_rating = models.IntegerField(default=0)

    def rata_rating(self):
        if self.jumlah_rating == 0:
            return 0
        return round(self.total_rating / self.jumlah_rating, 1)

    def __str__(self):
        return f"Profil {self.user.username}"


class Produk(models.Model):
    penjual = models.ForeignKey(User, on_delete=models.CASCADE, related_name='produk')
    nama_produk = models.CharField(max_length=200)
    harga = models.IntegerField()
    deskripsi = models.TextField()
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES)
    kondisi = models.CharField(max_length=10, choices=KONDISI_CHOICES, default='Bekas')
    game = models.CharField(max_length=50, choices=GAME_CHOICES)
    foto = models.ImageField(upload_to='produk/', blank=True, null=True)
    no_wa = models.CharField(max_length=20, blank=True)
    tanggal_upload = models.DateTimeField(auto_now_add=True)
    aktif = models.BooleanField(default=True)
    dilihat = models.IntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ready')

    class Meta:
        ordering = ['-tanggal_upload']

    def harga_format(self):
        return f"Rp {self.harga:,.0f}".replace(',', '.')

    def __str__(self):
        return self.nama_produk


class Chat(models.Model):
    pengirim = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pesan_keluar')
    penerima = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pesan_masuk')
    produk = models.ForeignKey(Produk, on_delete=models.SET_NULL, null=True, blank=True)
    pesan = models.TextField()
    waktu = models.DateTimeField(auto_now_add=True)
    sudah_dibaca = models.BooleanField(default=False)

    class Meta:
        ordering = ['waktu']

    def __str__(self):
        return f"{self.pengirim} → {self.penerima}: {self.pesan[:30]}"


class Rating(models.Model):
    pemberi = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rating_diberikan')
    penerima = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rating_diterima')
    nilai = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    komentar = models.TextField(blank=True)
    tanggal = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('pemberi', 'penerima')

    def __str__(self):
        return f"{self.pemberi} → {self.penerima}: {self.nilai}★"


class Favorit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorit')
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE)
    tanggal = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'produk')


class Testimoni(models.Model):
    nama_pembeli = models.CharField(max_length=100)
    game = models.CharField(max_length=50, choices=GAME_CHOICES)
    keterangan = models.TextField()
    screenshot = models.ImageField(upload_to='testimoni/')
    tanggal = models.DateTimeField(auto_now_add=True)
    aktif = models.BooleanField(default=True)

    class Meta:
        ordering = ['-tanggal']

    def __str__(self):
        return f"Testimoni {self.nama_pembeli} - {self.game}"


class Laporan(models.Model):
    ALASAN_CHOICES = [
        ('Penipuan', 'Penipuan'),
        ('Spam', 'Spam'),
        ('Akun Palsu', 'Akun Palsu'),
        ('Konten Tidak Sesuai', 'Konten Tidak Sesuai'),
        ('Lainnya', 'Lainnya'),
    ]
    pelapor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='laporan_dibuat')
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE)
    alasan = models.CharField(max_length=30, choices=ALASAN_CHOICES)
    keterangan = models.TextField(blank=True)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Laporan: {self.produk} oleh {self.pelapor}"
