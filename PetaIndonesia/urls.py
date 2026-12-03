from django.urls import path
from . import views
from . import view_peta

urlpatterns = [
    path('welcome/', views.welcome, name='welcome'),

    path('', views.index, name='index'),

    path('petadua/', view_peta.petadua, name='petadua'),

    path('petani_jawa/', view_peta.petani_jawa, name='petani_jawa'),

    path('peta_provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
]