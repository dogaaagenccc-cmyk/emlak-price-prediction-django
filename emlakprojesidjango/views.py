import pandas as pd
from django.shortcuts import render

from functions import prepare_data, select_list


def index(request):
    ilceler, kat = select_list()
    if request.method == 'POST':
        ilce = request.POST.get('ilce')
        mahalle = request.POST.get('mahalle')
        metrekare = int(request.POST.get('metrekare'))
        oda_sayisi = int(request.POST.get('oda_sayisi'))
        salon_sayisi = int(request.POST.get('salon_sayisi'))
        banyo_sayisi = int(request.POST.get('banyo_sayisi'))
        bina_yasi = int(request.POST.get('bina_yasi'))
        daire_kat = request.POST.get('daire_kat')
        site_icinde = request.POST.get('site_icinde')

        tahmin_fiyat = prepare_data(ilce, mahalle, metrekare, oda_sayisi,
                                    salon_sayisi, banyo_sayisi, bina_yasi,
                                    daire_kat, site_icinde)

        return render(request, 'index.html', {'tahmin_fiyat': tahmin_fiyat[0]})

    return render(request, 'index.html', {'ilceler': ilceler, 'kat': kat})

from django.http import JsonResponse

def get_mahalleler(request, ilce):
    data = pd.read_csv("emlak-data/istanbuldata.csv")
    mahalleler = data[data["konum"].str.startswith(ilce)]["konum"].apply(lambda x: x.split(",")[1]).unique()
    return JsonResponse(list(mahalleler), safe=False)
