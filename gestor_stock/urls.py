from django.urls import path
from . import views

app_name = 'gestor_stock'

urlpatterns = [
    path('', views.lista_productos, name='lista_productos'),
    path('agregar-producto/', views.agregar_producto, name='agregar_producto'),
    # path('productos/', views.listar_productos, name='listar_productos')
]
