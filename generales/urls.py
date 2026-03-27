from django.urls import path
from . import views

app_name = 'generales'

urlpatterns = [
    path('', views.home, name='home'),
    path('detalles/', views.detalles, name='detalles'),
    path('listado/', views.listado, name='listado'),
    path('crear/', views.crear, name='crear'),
]
