from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cari/', views.cari_produk, name='cari'),
    path('produk/<int:pk>/', views.detail_produk, name='detail_produk'),
    path('jual/', views.jual_barang, name='jual_barang'),
    path('produk/<int:pk>/edit/', views.edit_produk, name='edit_produk'),
    path('produk/<int:pk>/hapus/', views.hapus_produk, name='hapus_produk'),
    path('produk/<int:pk>/toggle-status/', views.toggle_status, name='toggle_status'),
    path('game/<str:game>/', views.grup_game, name='grup_game'),
    path('profil/<str:username>/', views.profil_pengguna, name='profil'),
    path('edit-profil/', views.edit_profil, name='edit_profil'),
    # Testimoni
    path('testimoni/', views.testimoni_list, name='testimoni_list'),
    path('testimoni/tambah/', views.tambah_testimoni, name='tambah_testimoni'),
    path('testimoni/<int:pk>/hapus/', views.hapus_testimoni, name='hapus_testimoni'),
    # Info pages
    path('tentang/', views.tentang, name='tentang'),
    path('kontak/', views.kontak, name='kontak'),
    path('cara-jual/', views.cara_jual, name='cara_jual'),
    # Auth (admin only)
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
