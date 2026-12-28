from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import UnidadeViewSet, CategoriaViewSet, PontoViewSet, SolicitacaoViewSet, ColetaViewSet

router = DefaultRouter()
router.register("unidades", UnidadeViewSet)
router.register("categorias-residuos", CategoriaViewSet)
router.register("pontos-coleta", PontoViewSet)
router.register("solicitacoes", SolicitacaoViewSet)
router.register("coletas", ColetaViewSet)

urlpatterns = [path("", include(router.urls))]
