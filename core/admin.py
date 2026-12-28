from django.contrib import admin
from .models import Unidade, CategoriaResiduo, PontoColeta, Equipe, Veiculo, Solicitacao, Coleta, Notificacao

@admin.register(Unidade)
class UnidadeAdmin(admin.ModelAdmin):
    list_display = ("nome", "responsavel", "cidade", "ativa")
    search_fields = ("nome", "responsavel", "cidade")
    list_filter = ("ativa", "cidade")

@admin.register(CategoriaResiduo)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "reciclavel")
    list_filter = ("reciclavel",)

@admin.register(PontoColeta)
class PontoAdmin(admin.ModelAdmin):
    list_display = ("nome", "unidade", "ativo")
    list_filter = ("ativo",)

@admin.register(Equipe)
class EquipeAdmin(admin.ModelAdmin):
    list_display = ("nome", "responsavel", "ativa")

@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ("placa", "identificacao", "capacidade_kg", "ativo")

@admin.register(Solicitacao)
class SolicitacaoAdmin(admin.ModelAdmin):
    list_display = ("id", "unidade", "categoria", "status", "prioridade", "data_solicitada")
    list_filter = ("status", "prioridade", "categoria")
    search_fields = ("unidade__nome", "descricao")

@admin.register(Coleta)
class ColetaAdmin(admin.ModelAdmin):
    list_display = ("solicitacao", "equipe", "veiculo", "data_programada", "peso_coletado_kg")

admin.site.register(Notificacao)
