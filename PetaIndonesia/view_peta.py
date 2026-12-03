from django.shortcuts import render


def petadua(request):
    return render(request, 'PetaIndonesia/petadua.html')


def petani_jawa(request):
    return render(request, 'PetaIndonesia/petani_jawa.html')


def peta_provinsi(request):
    return render(request, 'PetaIndonesia/peta_provinsi.html')