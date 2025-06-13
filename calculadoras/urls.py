from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='index'),
    path('imc/', views.imc, name='imc'),
    path('prestamos/', views.prestamos, name='prestamos'),
    path('calorias/', views.calorias, name='calorias'),
    path('edad/', views.edad, name='edad'),
    path('divisas/', views.divisas, name='divisas'),
    path('edad-gestantes/', views.edadGestantes, name='edad-gestantes'),
    
]   + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
