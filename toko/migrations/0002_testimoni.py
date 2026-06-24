from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('toko', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Testimoni',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nama_pembeli', models.CharField(max_length=100)),
                ('game', models.CharField(max_length=50, choices=[('Valorant', 'Valorant'), ('Dragon Nest Classic', 'Dragon Nest Classic'), ('Mobile Legends', 'Mobile Legends')])),
                ('keterangan', models.TextField()),
                ('screenshot', models.ImageField(upload_to='testimoni/')),
                ('tanggal', models.DateTimeField(auto_now_add=True)),
                ('aktif', models.BooleanField(default=True)),
            ],
            options={
                'ordering': ['-tanggal'],
            },
        ),
    ]
