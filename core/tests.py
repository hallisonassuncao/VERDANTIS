from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Unidade, CategoriaResiduo, PontoColeta, Solicitacao

class VerdantisTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="teste", password="SenhaForte123!")
        self.unidade = Unidade.objects.create(nome="Unidade Central", responsavel="Equipe", endereco="Rua A")
        self.categoria = CategoriaResiduo.objects.create(nome="Papel", reciclavel=True)
        self.ponto = PontoColeta.objects.create(unidade=self.unidade, nome="Ponto 01", endereco="Rua A")

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_dashboard_authenticated(self):
        self.client.login(username="teste", password="SenhaForte123!")
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "VERDANTIS")

    def test_create_solicitacao_model(self):
        solicitacao = Solicitacao.objects.create(
            unidade=self.unidade, ponto=self.ponto, categoria=self.categoria,
            quantidade_estimada_kg=12, criada_por=self.user
        )
        self.assertEqual(solicitacao.status, "aberta")
