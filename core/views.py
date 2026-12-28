import csv
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Unidade, CategoriaResiduo, PontoColeta, Equipe, Veiculo, Solicitacao, Coleta
from .forms import UnidadeForm, CategoriaForm, PontoForm, EquipeForm, VeiculoForm, SolicitacaoForm, ColetaForm

@login_required
def dashboard(request):
    total_unidades = Unidade.objects.filter(ativa=True).count()
    total_solicitacoes = Solicitacao.objects.count()
    pendentes = Solicitacao.objects.filter(status__in=["aberta", "programada", "em_atendimento"]).count()
    concluidas = Solicitacao.objects.filter(status="concluida").count()
    peso = Coleta.objects.aggregate(total=Sum("peso_coletado_kg"))["total"] or 0
    recentes = Solicitacao.objects.select_related("unidade", "categoria")[:7]
    categorias = CategoriaResiduo.objects.annotate(total=Count("solicitacao"))
    context = {
        "total_unidades": total_unidades, "total_solicitacoes": total_solicitacoes,
        "pendentes": pendentes, "concluidas": concluidas, "peso_total": peso,
        "recentes": recentes, "categorias": categorias,
    }
    return render(request, "core/dashboard.html", context)

@login_required
def lista(request, model_name):
    configs = {
        "unidades": (Unidade, "Unidades", ["nome", "responsavel", "cidade"]),
        "categorias": (CategoriaResiduo, "Categorias de resíduos", ["nome", "reciclavel"]),
        "pontos": (PontoColeta, "Pontos de coleta", ["nome", "unidade", "endereco"]),
        "equipes": (Equipe, "Equipes", ["nome", "responsavel", "ativa"]),
        "veiculos": (Veiculo, "Veículos", ["placa", "identificacao", "capacidade_kg"]),
        "solicitacoes": (Solicitacao, "Solicitações", ["id", "unidade", "categoria", "status", "prioridade"]),
        "coletas": (Coleta, "Coletas", ["solicitacao", "equipe", "veiculo", "data_programada", "peso_coletado_kg"]),
    }
    if model_name not in configs:
        return redirect("dashboard")
    model, titulo, fields = configs[model_name]
    return render(request, "core/lista.html", {"objetos": model.objects.all(), "titulo": titulo, "fields": fields, "model_name": model_name})

@login_required
def criar(request, model_name):
    configs = {"unidades": UnidadeForm, "categorias": CategoriaForm, "pontos": PontoForm,
               "equipes": EquipeForm, "veiculos": VeiculoForm, "solicitacoes": SolicitacaoForm}
    form_class = configs.get(model_name)
    if not form_class:
        return redirect("dashboard")
    form = form_class(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        if isinstance(obj, Solicitacao):
            obj.criada_por = request.user
        obj.save()
        messages.success(request, "Registro cadastrado com sucesso.")
        return redirect("lista", model_name=model_name)
    return render(request, "core/form.html", {"form": form, "titulo": "Novo registro", "voltar": model_name})

@login_required
def editar(request, model_name, pk):
    configs = {"unidades": (Unidade, UnidadeForm), "categorias": (CategoriaResiduo, CategoriaForm),
               "pontos": (PontoColeta, PontoForm), "equipes": (Equipe, EquipeForm),
               "veiculos": (Veiculo, VeiculoForm), "solicitacoes": (Solicitacao, SolicitacaoForm)}
    if model_name not in configs:
        return redirect("dashboard")
    model, form_class = configs[model_name]
    obj = get_object_or_404(model, pk=pk)
    form = form_class(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Registro atualizado.")
        return redirect("lista", model_name=model_name)
    return render(request, "core/form.html", {"form": form, "titulo": "Editar registro", "voltar": model_name})

@login_required
def excluir(request, model_name, pk):
    models = {"unidades": Unidade, "categorias": CategoriaResiduo, "pontos": PontoColeta,
              "equipes": Equipe, "veiculos": Veiculo, "solicitacoes": Solicitacao}
    model = models.get(model_name)
    if model:
        obj = get_object_or_404(model, pk=pk)
        if request.method == "POST":
            obj.delete()
            messages.success(request, "Registro excluído.")
            return redirect("lista", model_name=model_name)
        return render(request, "core/confirmar_exclusao.html", {"obj": obj, "model_name": model_name})
    return redirect("dashboard")

@login_required
def programar_coleta(request, pk):
    solicitacao = get_object_or_404(Solicitacao, pk=pk)
    coleta = getattr(solicitacao, "coleta", None)
    form = ColetaForm(request.POST or None, instance=coleta)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.solicitacao = solicitacao
        obj.save()
        solicitacao.status = "programada"
        solicitacao.data_programada = obj.data_programada
        solicitacao.save(update_fields=["status", "data_programada"])
        messages.success(request, "Coleta programada com sucesso.")
        return redirect("lista", model_name="solicitacoes")
    return render(request, "core/form.html", {"form": form, "titulo": "Programar coleta", "voltar": "solicitacoes"})

@login_required
def concluir_coleta(request, pk):
    coleta = get_object_or_404(Coleta, pk=pk)
    if request.method == "POST":
        coleta.concluida_em = timezone.now()
        coleta.save(update_fields=["concluida_em"])
        coleta.solicitacao.status = "concluida"
        coleta.solicitacao.save(update_fields=["status"])
        messages.success(request, "Coleta marcada como concluída.")
    return redirect("lista", model_name="coletas")

@login_required
def relatorio_csv(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="relatorio_verdantis.csv"'
    response.write("\ufeff")
    writer = csv.writer(response, delimiter=";")
    writer.writerow(["Solicitação", "Unidade", "Categoria", "Status", "Prioridade", "Peso coletado (kg)"])
    for s in Solicitacao.objects.select_related("unidade", "categoria").all():
        peso = getattr(getattr(s, "coleta", None), "peso_coletado_kg", "")
        writer.writerow([s.pk, s.unidade.nome, s.categoria.nome, s.get_status_display(), s.get_prioridade_display(), peso or ""])
    return response
