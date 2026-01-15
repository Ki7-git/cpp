from django.db import models

class PenilaianHP(models.Model):
    nama_hp = models.CharField(max_length=150)
    harga = models.IntegerField()
    ram = models.CharField(max_length=10)
    prosesor = models.CharField(max_length=10)
    baterai = models.CharField(max_length=10)

    nilai_fuzzy = models.FloatField()
    status = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_hp} - {self.nilai_fuzzy}"
