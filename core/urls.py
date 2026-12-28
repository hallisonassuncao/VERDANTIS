from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("dados/<str:model_name>/", views.lista, name="lista"),
    path("dados/<str:model_name>/novo/", views.criar, name="criar"),
    path("dados/<str:model_name>/<int:pk>/editar/", views.editar, name="editar"),
    path("dados/<str:model_name>/<int:pk>/excluir/", views.excluir, name="excluir"),
    path("solicitacoes/<int:pk>/programar/", views.programar_coleta, name="programar_coleta"),
    path("coletas/<int:pk>/concluir/", views.concluir_coleta, name="concluir_coleta"),
    path("relatorios/exportar-csv/", views.relatorio_csv, name="relatorio_csv"),
]
