
import requests
from django.shortcuts import render

def index(request):
    url = "https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()
        gempa = data["Infogempa"]["gempa"][:15]

    except Exception as e:
        gempa = []
        print("Gagal mengambil data BMKG:", e)

    return render(request, "gempabumi/index.html", {
        "gempa": gempa
    })
