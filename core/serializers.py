from rest_framework import serializers
from .models import Unidade, CategoriaResiduo, PontoColeta, Solicitacao, Coleta

class UnidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unidade
        fields = "__all__"

class CategoriaResiduoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaResiduo
        fields = "__all__"

class PontoColetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PontoColeta
        fields = "__all__"

class SolicitacaoSerializer(serializers.ModelSerializer):
    unidade_nome = serializers.CharField(source="unidade.nome", read_only=True)
    categoria_nome = serializers.CharField(source="categoria.nome", read_only=True)
    class Meta:
        model = Solicitacao
        fields = "__all__"
        read_only_fields = ["data_solicitada", "criada_por"]

class ColetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coleta
        fields = "__all__"
