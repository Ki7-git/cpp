from django.core.management.base import BaseCommand
from spk.models import PenilaianHP

class Command(BaseCommand):
    help = 'Mengisi 40 dataset smartphone gaming (nilai tetap)'

    def handle(self, *args, **kwargs):
        PenilaianHP.objects.all().delete()

        dataset = [
            # nama_hp, harga, ram, prosesor, baterai, nilai_fuzzy
            ("ASUS ROG Phone 5", 12000000, "tinggi", "tinggi", "tinggi", 0.92),
            ("ASUS ROG Phone 6", 13500000, "tinggi", "tinggi", "tinggi", 0.94),
            ("ASUS ROG Phone 7", 15000000, "tinggi", "tinggi", "tinggi", 0.96),
            ("Xiaomi Black Shark 4", 8000000, "tinggi", "tinggi", "tinggi", 0.85),
            ("Xiaomi Black Shark 5", 9500000, "tinggi", "tinggi", "tinggi", 0.88),
            ("Poco F4 GT", 8500000, "tinggi", "tinggi", "tinggi", 0.86),

            ("Samsung Galaxy S23", 11000000, "tinggi", "tinggi", "sedang", 0.82),
            ("Samsung Galaxy S22", 10000000, "tinggi", "tinggi", "sedang", 0.80),
            ("iPhone 13", 13000000, "tinggi", "tinggi", "sedang", 0.83),
            ("iPhone 14", 14500000, "tinggi", "tinggi", "sedang", 0.85),

            ("Realme GT Neo 3", 6500000, "sedang", "tinggi", "tinggi", 0.78),
            ("Realme GT 2 Pro", 9000000, "tinggi", "tinggi", "sedang", 0.81),
            ("Vivo iQOO Neo 7", 6000000, "sedang", "tinggi", "tinggi", 0.77),
            ("Vivo iQOO 11", 10000000, "tinggi", "tinggi", "tinggi", 0.90),
            ("Oppo Reno 8 Pro", 7500000, "sedang", "sedang", "sedang", 0.70),
            ("Oppo Find X5", 11000000, "tinggi", "tinggi", "sedang", 0.82),

            ("Infinix Zero Ultra", 5000000, "sedang", "sedang", "tinggi", 0.72),
            ("Infinix GT 10 Pro", 4500000, "sedang", "sedang", "tinggi", 0.71),
            ("Tecno Phantom X2", 7000000, "sedang", "tinggi", "sedang", 0.74),
            ("Tecno Pova 5 Pro", 3500000, "sedang", "sedang", "tinggi", 0.68),

            ("Samsung Galaxy A54", 6000000, "sedang", "sedang", "sedang", 0.69),
            ("Samsung Galaxy A34", 5000000, "sedang", "sedang", "tinggi", 0.70),
            ("Redmi Note 12 Pro", 4500000, "sedang", "sedang", "tinggi", 0.71),
            ("Redmi K50", 6500000, "sedang", "tinggi", "tinggi", 0.79),
            ("Poco X5 Pro", 4000000, "sedang", "sedang", "tinggi", 0.72),
            ("Poco F5", 5500000, "sedang", "tinggi", "tinggi", 0.80),

            ("Realme Narzo 60", 3500000, "sedang", "sedang", "tinggi", 0.66),
            ("Realme C55", 3000000, "rendah", "rendah", "sedang", 0.52),
            ("Vivo Y36", 3200000, "rendah", "rendah", "sedang", 0.53),
            ("Oppo A78", 3800000, "sedang", "sedang", "tinggi", 0.67),

            ("Samsung Galaxy M14", 2800000, "rendah", "rendah", "tinggi", 0.55),
            ("Samsung Galaxy A14", 2600000, "rendah", "rendah", "sedang", 0.51),
            ("Redmi 12", 2300000, "rendah", "rendah", "sedang", 0.49),
            ("Redmi 10", 2500000, "rendah", "rendah", "sedang", 0.50),
            ("Infinix Hot 30", 2200000, "rendah", "rendah", "tinggi", 0.54),
            ("Infinix Note 12", 2700000, "rendah", "rendah", "sedang", 0.52),

            ("Tecno Spark 10", 2000000, "rendah", "rendah", "sedang", 0.47),
            ("Realme C33", 2100000, "rendah", "rendah", "sedang", 0.48),
        ]

        # SORT BY NILAI FUZZY DESC (RANKING OTOMATIS)
        dataset_sorted = sorted(dataset, key=lambda x: x[5], reverse=True)

        for rank, (nama, harga, ram, prosesor, baterai, nilai) in enumerate(dataset_sorted, start=1):
            status = "Sangat Layak" if nilai >= 0.75 else "Layak" if nilai >= 0.55 else "Tidak Layak"

            PenilaianHP.objects.create(
    nama_hp=nama,
    harga=harga,
    ram=ram,
    prosesor=prosesor,
    baterai=baterai,
    nilai_fuzzy=nilai,
    status=status
)

        self.stdout.write(self.style.SUCCESS("✅ 40 dataset smartphone gaming berhasil di-seed dengan nilai tetap & ranking otomatis"))
