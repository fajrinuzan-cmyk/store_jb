from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Q
from .models import Produk, ProfilPengguna, Testimoni, GAME_CHOICES, KATEGORI_CHOICES
from .forms import ProfilForm, ProdukForm, TestimoniForm
from django.contrib.auth.models import User


def home(request):
    game_filter = request.GET.get('game', '')
    produk_terbaru = Produk.objects.filter(aktif=True)
    if game_filter:
        produk_terbaru = produk_terbaru.filter(game=game_filter)
    produk_terbaru = produk_terbaru[:12]

    testimoni_list = Testimoni.objects.filter(aktif=True)[:6]

    return render(request, 'home.html', {
        'produk_terbaru': produk_terbaru,
        'game_list': GAME_CHOICES,
        'game_filter': game_filter,
        'testimoni_list': testimoni_list,
    })


def cari_produk(request):
    query = request.GET.get('q', '')
    kategori = request.GET.get('kategori', '')
    game = request.GET.get('game', '')
    status = request.GET.get('status', '')
    urut = request.GET.get('urut', 'terbaru')
    harga_min = request.GET.get('harga_min', '')
    harga_max = request.GET.get('harga_max', '')

    produk = Produk.objects.filter(aktif=True)

    if query:
        produk = produk.filter(Q(nama_produk__icontains=query) | Q(deskripsi__icontains=query))
    if kategori:
        produk = produk.filter(kategori=kategori)
    if game:
        produk = produk.filter(game=game)
    if status:
        produk = produk.filter(status=status)
    if harga_min:
        produk = produk.filter(harga__gte=int(harga_min))
    if harga_max:
        produk = produk.filter(harga__lte=int(harga_max))

    if urut == 'termurah':
        produk = produk.order_by('harga')
    elif urut == 'termahal':
        produk = produk.order_by('-harga')
    else:
        produk = produk.order_by('-tanggal_upload')

    return render(request, 'cari.html', {
        'produk': produk,
        'query': query,
        'kategori': kategori,
        'game': game,
        'status': status,
        'urut': urut,
        'kategori_list': KATEGORI_CHOICES,
        'game_list': GAME_CHOICES,
    })


def detail_produk(request, pk):
    produk = get_object_or_404(Produk, pk=pk, aktif=True)
    produk.dilihat += 1
    produk.save()

    produk_lain = Produk.objects.filter(aktif=True, game=produk.game).exclude(pk=pk)[:4]

    return render(request, 'detail_produk.html', {
        'produk': produk,
        'produk_lain': produk_lain,
    })


@login_required
def jual_barang(request):
    if not request.user.is_staff:
        messages.error(request, 'Hanya admin yang dapat menambahkan stock.')
        return redirect('home')
    if request.method == 'POST':
        form = ProdukForm(request.POST, request.FILES)
        if form.is_valid():
            produk = form.save(commit=False)
            produk.penjual = request.user
            produk.save()
            messages.success(request, 'Stock berhasil diupload!')
            return redirect('detail_produk', pk=produk.pk)
    else:
        form = ProdukForm()
    return render(request, 'jual_barang.html', {'form': form})


@login_required
def edit_produk(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if not request.user.is_staff and produk.penjual != request.user:
        messages.error(request, 'Tidak punya izin.')
        return redirect('home')
    if request.method == 'POST':
        form = ProdukForm(request.POST, request.FILES, instance=produk)
        if form.is_valid():
            form.save()
            messages.success(request, 'Stock berhasil diperbarui!')
            return redirect('detail_produk', pk=produk.pk)
    else:
        form = ProdukForm(instance=produk)
    return render(request, 'jual_barang.html', {'form': form, 'edit': True, 'produk': produk})


@login_required
def hapus_produk(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if not request.user.is_staff and produk.penjual != request.user:
        return redirect('home')
    if request.method == 'POST':
        produk.aktif = False
        produk.save()
        messages.success(request, 'Stock berhasil dihapus.')
        return redirect('home')
    return render(request, 'konfirmasi_hapus.html', {'produk': produk})


@login_required
def toggle_status(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if not request.user.is_staff and produk.penjual != request.user:
        return redirect('home')
    if produk.status == 'ready':
        produk.status = 'sold'
        messages.success(request, 'Status diubah menjadi SOLD.')
    else:
        produk.status = 'ready'
        messages.success(request, 'Status diubah menjadi READY.')
    produk.save()
    return redirect('detail_produk', pk=pk)


def profil_pengguna(request, username):
    user = get_object_or_404(User, username=username)
    try:
        profil = user.profil
    except ProfilPengguna.DoesNotExist:
        profil = ProfilPengguna.objects.create(user=user)
    produk_dijual = Produk.objects.filter(penjual=user, aktif=True)
    return render(request, 'profil.html', {
        'profil_user': user,
        'profil': profil,
        'produk_dijual': produk_dijual,
    })


@login_required
def edit_profil(request):
    try:
        profil = request.user.profil
    except ProfilPengguna.DoesNotExist:
        profil = ProfilPengguna.objects.create(user=request.user)
    if request.method == 'POST':
        form = ProfilForm(request.POST, request.FILES, instance=profil)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil berhasil diperbarui!')
            return redirect('profil', username=request.user.username)
    else:
        form = ProfilForm(instance=profil)
    return render(request, 'edit_profil.html', {'form': form})


def grup_game(request, game):
    produk = Produk.objects.filter(aktif=True, game=game)
    return render(request, 'grup_game.html', {
        'game': game,
        'produk': produk,
        'game_list': GAME_CHOICES,
    })


# ── Testimoni ─────────────────────────────────────────────
def testimoni_list(request):
    game = request.GET.get('game', '')
    testimoni = Testimoni.objects.filter(aktif=True)
    if game:
        testimoni = testimoni.filter(game=game)
    return render(request, 'testimoni.html', {
        'testimoni': testimoni,
        'game_list': GAME_CHOICES,
        'game_filter': game,
    })


@login_required
def tambah_testimoni(request):
    if not request.user.is_staff:
        messages.error(request, 'Hanya admin yang dapat menambah testimoni.')
        return redirect('testimoni_list')
    if request.method == 'POST':
        form = TestimoniForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Testimoni berhasil ditambahkan!')
            return redirect('testimoni_list')
    else:
        form = TestimoniForm()
    return render(request, 'tambah_testimoni.html', {'form': form})


@login_required
def hapus_testimoni(request, pk):
    if not request.user.is_staff:
        return redirect('testimoni_list')
    testimoni = get_object_or_404(Testimoni, pk=pk)
    if request.method == 'POST':
        testimoni.aktif = False
        testimoni.save()
        messages.success(request, 'Testimoni berhasil dihapus.')
    return redirect('testimoni_list')


# ── Info pages ───────────────────────────────────────────
def tentang(request):
    return render(request, 'tentang.html')


def kontak(request):
    return render(request, 'kontak.html')


def cara_jual(request):
    return render(request, 'cara_jual.html')


# ── Auth (admin only) ────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next', '/')
            return redirect(next_url)
        else:
            messages.error(request, 'Username atau password salah.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')
