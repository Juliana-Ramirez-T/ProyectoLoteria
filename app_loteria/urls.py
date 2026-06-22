from django.urls import path
from . import views

app_name = 'app_loteria'

urlpatterns = [
    path('loterias/nuevo/', views.registrar_numero_loteria, name='registrar_numero_loteria'),
    path('loterias/', views.listar_numeros_loteria, name='listar_numeros_loteria'),
    path('loterias/<int:id>/editar/', views.editar_numero_loteria, name='editar_numero_loteria'),
    path('loterias/<int:id>/eliminar/', views.eliminar_numero_loteria, name='eliminar_numero_loteria'),
]
