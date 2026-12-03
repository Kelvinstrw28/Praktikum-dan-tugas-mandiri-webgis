from django.shortcuts import render
from django.http import HttpResponse

def welcome(request):
    return HttpResponse("<h1>Selamat Datang di WebGIS!</h1>")

def index(request):
    return render(request, 'PetaIndonesia/index.html')