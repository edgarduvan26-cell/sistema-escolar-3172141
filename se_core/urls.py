from django.urls import path

from se_core.vistas.navegacion.principal import index, acercade, misionvision, contactenos, inicio_frm

urlpatterns = [
    path('index', index, name='index'),
    path('acerca_de/', acercade, name='acercade'),
    path('misionvision', misionvision, name='misionvision'),
    path('contactenos', contactenos, name='contactenos'),
    path('inicio_frm', inicio_frm, name='inicio_frm'),

]