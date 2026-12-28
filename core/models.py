from django.db import models
from django.contrib.auth.models import User

class Unidade(models.Model):
    nome = models.CharField(max_length=140)
    documento = models.CharField(max_length=30, blank=True)
    responsavel = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=30, blank=True)
    endereco = models.CharField(max_length=220)
    cidade = models.CharField(max_length=100, default="Brasília")
    ativa = models.BooleanField(default=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Unidade"
        verbose_name_plural = "Unidades"

    def __str__(self):
        return self.nome

class CategoriaResiduo(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True)
    reciclavel = models.BooleanField(default=True)
    cor = models.CharField(max_length=20, default="#16866f")

    class Meta:
        ordering = ["nome"]
        verbose_name = "Categoria de resíduo"
        verbose_name_plural = "Categorias de resíduos"

    def __str__(self):
        return self.nome

class PontoColeta(models.Model):
    unidade = models.ForeignKey(Unidade, on_delete=models.CASCADE, related_name="pontos")
    nome = models.CharField(max_length=120)
    endereco = models.CharField(max_length=220)
    instrucoes = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["unidade__nome", "nome"]
        verbose_name = "Ponto de coleta"
        verbose_name_plural = "Pontos de coleta"

    def __str__(self):
        return f"{self.nome} — {self.unidade.nome}"

class Equipe(models.Model):
    nome = models.CharField(max_length=120)
    responsavel = models.CharField(max_length=120)
    telefone = models.CharField(max_length=30, blank=True)
    ativa = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Equipe"
        verbose_name_plural = "Equipes"

    def __str__(self):
        return self.nome

class Veiculo(models.Model):
    placa = models.CharField(max_length=10, unique=True)
    identificacao = models.CharField(max_length=100)
    capacidade_kg = models.DecimalField(max_digits=10, decimal_places=2)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["placa"]
        verbose_name = "Veículo"
        verbose_name_plural = "Veículos"

    def __str__(self):
        return f"{self.placa} — {self.identificacao}"

class Solicitacao(models.Model):
    STATUS = [
        ("aberta", "Aberta"), ("programada", "Programada"),
        ("em_atendimento", "Em atendimento"), ("concluida", "Concluída"),
        ("cancelada", "Cancelada"),
    ]
    PRIORIDADES = [("baixa", "Baixa"), ("normal", "Normal"), ("alta", "Alta"), ("urgente", "Urgente")]
    unidade = models.ForeignKey(Unidade, on_delete=models.PROTECT, related_name="solicitacoes")
    ponto = models.ForeignKey(PontoColeta, on_delete=models.PROTECT, related_name="solicitacoes")
    categoria = models.ForeignKey(CategoriaResiduo, on_delete=models.PROTECT)
    descricao = models.TextField(blank=True)
    quantidade_estimada_kg = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    prioridade = models.CharField(max_length=12, choices=PRIORIDADES, default="normal")
    status = models.CharField(max_length=20, choices=STATUS, default="aberta")
    data_solicitada = models.DateTimeField(auto_now_add=True)
    data_programada = models.DateField(null=True, blank=True)
    criada_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["-data_solicitada"]
        verbose_name = "Solicitação"
        verbose_name_plural = "Solicitações"

    def __str__(self):
        return f"Coleta #{self.pk} — {self.unidade.nome}"

class Coleta(models.Model):
    solicitacao = models.OneToOneField(Solicitacao, on_delete=models.CASCADE, related_name="coleta")
    equipe = models.ForeignKey(Equipe, on_delete=models.PROTECT)
    veiculo = models.ForeignKey(Veiculo, on_delete=models.PROTECT)
    data_programada = models.DateField()
    peso_coletado_kg = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    destino = models.CharField(max_length=160, blank=True)
    ocorrencia = models.TextField(blank=True)
    concluida_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-data_programada"]
        verbose_name = "Coleta"
        verbose_name_plural = "Coletas"

    def __str__(self):
        return f"Coleta da solicitação #{self.solicitacao_id}"

class Notificacao(models.Model):
    titulo = models.CharField(max_length=140)
    mensagem = models.TextField()
    lida = models.BooleanField(default=False)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criada_em"]
        verbose_name = "Notificação"
        verbose_name_plural = "Notificações"

    def __str__(self):
        return self.titulo
