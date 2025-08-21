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
    path('gestantes/', views.lista_gestantes, name='lista_gestantes'),
    path('gestantes/nueva/', views.nueva_gestante, name='nueva_gestante'),
    path('gestantes/<int:gestante_id>/', views.detalle_gestante, name='detalle_gestante'),
    path('gestantes/<int:gestante_id>/agregar-control/', views.agregar_control, name='agregar_control'),
    path('gestantes/<int:gestante_id>/exportar-pdf/', views.exportar_pdf, name='exportar_pdf'),
    
]   + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
