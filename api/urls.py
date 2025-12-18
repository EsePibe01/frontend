from django.urls import path
from . import views

urlpatterns = [
    path('producto/', views.get_obtener_producto_random),
    path('productos/', views.get_obtener_todas),
]
