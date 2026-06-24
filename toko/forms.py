from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ProfilPengguna, Produk, Chat, Rating, Laporan, Testimoni, GAME_CHOICES


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    no_hp = forms.CharField(max_length=20, required=True)
    game_favorit = forms.ChoiceField(choices=GAME_CHOICES)

    class Meta:
        model = User
        fields = ['username', 'email', 'no_hp', 'game_favorit', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            ProfilPengguna.objects.create(
                user=user,
                no_hp=self.cleaned_data['no_hp'],
                game_favorit=self.cleaned_data['game_favorit'],
            )
        return user


class ProfilForm(forms.ModelForm):
    class Meta:
        model = ProfilPengguna
        fields = ['no_hp', 'game_favorit', 'foto_profil', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }


class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama_produk', 'harga', 'deskripsi', 'kategori', 'kondisi', 'game', 'status', 'foto', 'no_wa']
        widgets = {
            'deskripsi': forms.Textarea(attrs={'rows': 4}),
        }


class ChatForm(forms.ModelForm):
    class Meta:
        model = Chat
        fields = ['pesan']
        widgets = {
            'pesan': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Tulis pesan...'}),
        }


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['nilai', 'komentar']
        widgets = {
            'komentar': forms.Textarea(attrs={'rows': 3}),
        }


class LaporanForm(forms.ModelForm):
    class Meta:
        model = Laporan
        fields = ['alasan', 'keterangan']
        widgets = {
            'keterangan': forms.Textarea(attrs={'rows': 3}),
        }


class TestimoniForm(forms.ModelForm):
    class Meta:
        model = Testimoni
        fields = ['nama_pembeli', 'game', 'keterangan', 'screenshot']
        widgets = {
            'keterangan': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Keterangan transaksi, misal: Beli akun Valorant Plat rank, fast respon admin!'}),
            'nama_pembeli': forms.TextInput(attrs={'placeholder': 'Nama pembeli (boleh nama samaran)'}),
        }
        labels = {
            'nama_pembeli': 'Nama Pembeli',
            'game': 'Game',
            'keterangan': 'Keterangan Transaksi',
            'screenshot': 'Screenshot Bukti Transaksi',
        }
