from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_servicos, name="lista_servicos"),
    path("<int:id>/", views.detalhe_servico, name="detalhe_servico"),
]