from django.shortcuts import render, redirect, get_object_or_404
from .models import PenilaianHP


def index(request):
    context = {}

    if request.method == "POST":
        nama_hp = request.POST['nama_hp']
        harga = int(request.POST['harga'])
        ram = request.POST['ram']
        prosesor = request.POST['prosesor']
        baterai = request.POST['baterai']

        # ===== FUZZY TSUKAMOTO (VALUE BASED) =====
        nilai_harga = (
            1 if harga <= 3000000 else
            0.7 if harga <= 5000000 else
            0.4 if harga <= 7000000 else
            0.2
        )

        nilai_ram = {'rendah': 0.3, 'sedang': 0.7, 'tinggi': 1}[ram]
        nilai_prosesor = {'rendah': 0.3, 'sedang': 0.7, 'tinggi': 1}[prosesor]
        nilai_baterai = {'rendah': 0.4, 'sedang': 0.7, 'tinggi': 1}[baterai]

        nilai = round(
            nilai_harga * 0.3 +
            nilai_ram * 0.25 +
            nilai_prosesor * 0.3 +
            nilai_baterai * 0.15,
            2
        )

        status = (
            "Sangat Layak" if nilai >= 0.75 else
            "Layak" if nilai >= 0.55 else
            "Tidak Layak"
        )

        PenilaianHP.objects.create(
            nama_hp=nama_hp,
            harga=harga,
            ram=ram,
            prosesor=prosesor,
            baterai=baterai,
            nilai_fuzzy=nilai,
            status=status
        )

        context.update({
            'nilai': nilai,
            'status': status,
            'status_class': 'bagus' if nilai >= 0.75 else 'cukup' if nilai >= 0.55 else 'tidak'
        })

    # RIWAYAT DATASET
    context['data_penilaian'] = PenilaianHP.objects.all().order_by('-created_at')

    # RANKING DINAMIS
    context['ranking_hp'] = PenilaianHP.objects.order_by('-nilai_fuzzy')

    return render(request, 'index.html', context)


# =============================
# HAPUS DATASET (INI WAJIB ADA)
# =============================
def hapus_hp(request, id):
    hp = get_object_or_404(PenilaianHP, id=id)
    hp.delete()
    return redirect('/')
