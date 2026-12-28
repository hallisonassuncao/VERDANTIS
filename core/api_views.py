from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Unidade, CategoriaResiduo, PontoColeta, Solicitacao, Coleta
from .serializers import UnidadeSerializer, CategoriaResiduoSerializer, PontoColetaSerializer, SolicitacaoSerializer, ColetaSerializer

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

class UnidadeViewSet(BaseViewSet):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer

class CategoriaViewSet(BaseViewSet):
    queryset = CategoriaResiduo.objects.all()
    serializer_class = CategoriaResiduoSerializer

class PontoViewSet(BaseViewSet):
    queryset = PontoColeta.objects.select_related("unidade").all()
    serializer_class = PontoColetaSerializer

class SolicitacaoViewSet(BaseViewSet):
    queryset = Solicitacao.objects.select_related("unidade", "categoria", "ponto").all()
    serializer_class = SolicitacaoSerializer
    def perform_create(self, serializer):
        serializer.save(criada_por=self.request.user)

class ColetaViewSet(BaseViewSet):
    queryset = Coleta.objects.select_related("solicitacao", "equipe", "veiculo").all()
    serializer_class = ColetaSerializer
