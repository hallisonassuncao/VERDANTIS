from django import forms
from .models import Unidade, CategoriaResiduo, PontoColeta, Equipe, Veiculo, Solicitacao, Coleta

class StyledForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

class UnidadeForm(StyledForm):
    class Meta:
        model = Unidade
        fields = ["nome", "documento", "responsavel", "email", "telefone", "endereco", "cidade", "ativa"]

class CategoriaForm(StyledForm):
    class Meta:
        model = CategoriaResiduo
        fields = ["nome", "descricao", "reciclavel", "cor"]

class PontoForm(StyledForm):
    class Meta:
        model = PontoColeta
        fields = ["unidade", "nome", "endereco", "instrucoes", "ativo"]

class EquipeForm(StyledForm):
    class Meta:
        model = Equipe
        fields = ["nome", "responsavel", "telefone", "ativa"]

class VeiculoForm(StyledForm):
    class Meta:
        model = Veiculo
        fields = ["placa", "identificacao", "capacidade_kg", "ativo"]

class SolicitacaoForm(StyledForm):
    class Meta:
        model = Solicitacao
        fields = ["unidade", "ponto", "categoria", "descricao", "quantidade_estimada_kg", "prioridade"]

class ColetaForm(StyledForm):
    class Meta:
        model = Coleta
        fields = ["equipe", "veiculo", "data_programada", "peso_coletado_kg", "destino", "ocorrencia"]
        widgets = {"data_programada": forms.DateInput(attrs={"type": "date"})}
