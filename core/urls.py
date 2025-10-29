from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_api, name='get_api'),
    path('procurar_cep/<str:cep>/', views.procurar_cep, name='procurar_cep'),
]