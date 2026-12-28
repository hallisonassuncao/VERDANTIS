# VERDANTIS
### Plataforma Inteligente de Gestão de Resíduos e Coleta Seletiva

Sistema web desenvolvido com Django para organizar unidades geradoras, pontos de coleta, solicitações, equipes, veículos, operações e indicadores ambientais.

## Funcionalidades
- Autenticação de usuários e logout.
- Dashboard com indicadores de operação.
- CRUD de unidades, categorias, pontos de coleta, equipes e veículos.
- Abertura e acompanhamento de solicitações.
- Programação de coletas, registro de peso e conclusão.
- Exportação de solicitações em CSV.
- API REST com documentação Swagger.
- Painel administrativo Django.

## Requisitos
- Python 3.10 ou superior.
- Windows, Linux ou macOS.

## Instalação no Windows (PowerShell)
```powershell
cd VERDANTIS
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` e entre com o usuário criado.

## Endpoints
- `/api/` — rotas REST
- `/api/docs/` — Swagger
- `/api/schema/` — OpenAPI
- `/admin/` — administração Django

A API exige autenticação. Faça login no Django Admin ou configure autenticação DRF apropriada para clientes externos.

## Observações
Este repositório entrega uma base funcional para desenvolvimento e demonstração. Antes de produção, configure uma chave secreta forte, `DEBUG=False`, HTTPS, política de backup, autenticação adequada para API e revisão das permissões por perfil.
