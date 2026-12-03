
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('PetaIndonesia.urls')),
    path('gempabumi/', include('gempabumi.urls')),
]
