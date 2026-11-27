from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contacto/', views.contacto, name='contacto'),
    path('perfil/', views.perfil, name='perfil'),
    path('productos/', views.productos, name='productos'),
    path('sesion/', views.sesion, name='sesion'),
    path('registro/', views.registro, name='registro'),
    path('promociones/', views.promociones, name='promociones'),
    path('agregar-compra/', views.agregar_compra, name='agregar_compra'),
    path('mis-compras/', views.mis_compras, name='mis_compras'),
    path('vaciar-compras/', views.vaciar_compras, name='vaciar_compras'),
    path('validar-sesion/', views.validar_sesion, name='validar_sesion'),
    path('pago/', views.pago, name='pago'),
    path('procesar-pago/', views.procesar_pago, name='procesar_pago'),
]