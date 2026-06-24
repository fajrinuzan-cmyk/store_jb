from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='ProfilPengguna',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('no_hp', models.CharField(blank=True, max_length=20)),
                ('game_favorit', models.CharField(choices=[('Valorant', 'Valorant'), ('Dragon Nest Classic', 'Dragon Nest Classic'), ('Mobile Legends', 'Mobile Legends')], default='Valorant', max_length=50)),
                ('foto_profil', models.ImageField(blank=True, null=True, upload_to='profil/')),
                ('bio', models.TextField(blank=True)),
                ('total_rating', models.FloatField(default=0)),
                ('jumlah_rating', models.IntegerField(default=0)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='profil', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='Produk',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nama_produk', models.CharField(max_length=200)),
                ('harga', models.IntegerField()),
                ('deskripsi', models.TextField()),
                ('kategori', models.CharField(choices=[('Akun', 'Akun'), ('Diamond / Top Up', 'Diamond / Top Up'), ('Skin / Item', 'Skin / Item'), ('Boosting', 'Boosting'), ('Joki', 'Joki'), ('Bundle', 'Bundle'), ('Rare Account', 'Rare Account'), ('Currency', 'Currency'), ('Lainnya', 'Lainnya')], max_length=50)),
                ('kondisi', models.CharField(choices=[('Baru', 'Baru'), ('Bekas', 'Bekas')], default='Bekas', max_length=10)),
                ('game', models.CharField(choices=[('Valorant', 'Valorant'), ('Dragon Nest Classic', 'Dragon Nest Classic'), ('Mobile Legends', 'Mobile Legends')], max_length=50)),
                ('foto', models.ImageField(blank=True, null=True, upload_to='produk/')),
                ('no_wa', models.CharField(blank=True, max_length=20)),
                ('tanggal_upload', models.DateTimeField(auto_now_add=True)),
                ('aktif', models.BooleanField(default=True)),
                ('dilihat', models.IntegerField(default=0)),
                ('status', models.CharField(choices=[('ready', 'Ready'), ('sold', 'Sold')], default='ready', max_length=10)),
                ('penjual', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='produk', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-tanggal_upload']},
        ),
        migrations.CreateModel(
            name='Chat',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('pesan', models.TextField()),
                ('waktu', models.DateTimeField(auto_now_add=True)),
                ('sudah_dibaca', models.BooleanField(default=False)),
                ('pengirim', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pesan_keluar', to=settings.AUTH_USER_MODEL)),
                ('penerima', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pesan_masuk', to=settings.AUTH_USER_MODEL)),
                ('produk', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='toko.produk')),
            ],
            options={'ordering': ['waktu']},
        ),
        migrations.CreateModel(
            name='Rating',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nilai', models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])),
                ('komentar', models.TextField(blank=True)),
                ('tanggal', models.DateTimeField(auto_now_add=True)),
                ('pemberi', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rating_diberikan', to=settings.AUTH_USER_MODEL)),
                ('penerima', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='rating_diterima', to=settings.AUTH_USER_MODEL)),
            ],
            options={'unique_together': {('pemberi', 'penerima')}},
        ),
        migrations.CreateModel(
            name='Favorit',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tanggal', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='favorit', to=settings.AUTH_USER_MODEL)),
                ('produk', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='toko.produk')),
            ],
            options={'unique_together': {('user', 'produk')}},
        ),
        migrations.CreateModel(
            name='Laporan',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('alasan', models.CharField(choices=[('Penipuan', 'Penipuan'), ('Spam', 'Spam'), ('Akun Palsu', 'Akun Palsu'), ('Konten Tidak Sesuai', 'Konten Tidak Sesuai'), ('Lainnya', 'Lainnya')], max_length=30)),
                ('keterangan', models.TextField(blank=True)),
                ('tanggal', models.DateTimeField(auto_now_add=True)),
                ('pelapor', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='laporan_dibuat', to=settings.AUTH_USER_MODEL)),
                ('produk', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='toko.produk')),
            ],
        ),
    ]
