from django.contrib import admin
from .models import Produk, ProfilPengguna, Chat, Rating, Favorit, Laporan, Testimoni


@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):
    list_display = ['nama_produk', 'game', 'kategori', 'harga', 'status', 'penjual', 'tanggal_upload']
    list_filter = ['game', 'kategori', 'status', 'kondisi']
    search_fields = ['nama_produk', 'deskripsi']
    list_editable = ['status']


@admin.register(Testimoni)
class TestimoniAdmin(admin.ModelAdmin):
    list_display = ['nama_pembeli', 'game', 'tanggal', 'aktif']
    list_filter = ['game', 'aktif']
    list_editable = ['aktif']


admin.site.register(ProfilPengguna)
admin.site.register(Chat)
admin.site.register(Rating)
admin.site.register(Favorit)
admin.site.register(Laporan)
