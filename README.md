# ♻️ VERDANTIS
### Plataforma Inteligente de Gestão de Resíduos e Coleta Seletiva

<p align="center">
  <strong>Gestão ambiental inteligente, sustentabilidade e eficiência operacional em uma única plataforma.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/REST_API-009688?style=flat-square&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Swagger-85EA2D?style=flat-square&logo=swagger&logoColor=black" />
  <img src="https://img.shields.io/badge/Status-Em_Desenvolvimento-2E8B57?style=flat-square" />
</p>

---

## 🌱 Sobre o Projeto

O **VERDANTIS** é uma plataforma web desenvolvida para modernizar e centralizar a gestão de resíduos sólidos e operações de coleta seletiva.

A solução permite organizar unidades geradoras, pontos de coleta, equipes, veículos e solicitações, proporcionando maior controle operacional, rastreabilidade das atividades e acompanhamento de indicadores ambientais.

Com uma interface intuitiva e recursos de gerenciamento integrados, o sistema busca contribuir para operações mais eficientes e práticas sustentáveis.

## 🚀 Funcionalidades

- 🔐 **Autenticação:** login, gerenciamento de sessões e logout.
- 📊 **Dashboard:** indicadores operacionais e acompanhamento ambiental.
- 🏢 **Unidades geradoras:** cadastro e gerenciamento de unidades.
- ♻️ **Categorias de resíduos:** organização e classificação dos materiais.
- 📍 **Pontos de coleta:** controle dos locais de coleta seletiva.
- 👥 **Equipes:** gerenciamento das equipes operacionais.
- 🚛 **Veículos:** cadastro e controle da frota.
- 📋 **Solicitações:** abertura, acompanhamento e gerenciamento de solicitações.
- 📅 **Programação de coletas:** organização das operações de coleta.
- ⚖️ **Controle de pesagem:** registro de materiais coletados.
- 📈 **Indicadores ambientais:** acompanhamento dos resultados operacionais.
- 📁 **Exportação CSV:** geração de relatórios de solicitações.
- 🔌 **API REST:** integração com outros sistemas.
- 📚 **Swagger:** documentação interativa da API.
- ⚙️ **Painel administrativo:** gerenciamento pelo Django Admin.

## 🛠️ Tecnologias

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework web |
| Django REST Framework | Desenvolvimento da API |
| SQLite | Banco de dados |
| Swagger / OpenAPI | Documentação da API |
| HTML5 | Estrutura das interfaces |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade |

## 📂 Estrutura do Projeto

```text
VERDANTIS/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   └── admin.py
│
├── templates/
│
├── static/
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 💻 Instalação e Execução

### Requisitos

- Python 3.10 ou superior.
- Git.
- Windows, Linux ou macOS.

### 1. Clonar o repositório

```bash
git clone https://github.com/hallisonassuncao/VERDANTIS.git
```

### 2. Acessar a pasta

```bash
cd VERDANTIS
```

### 3. Criar ambiente virtual

```bash
py -m venv .venv
```

### 4. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Configurar variáveis de ambiente

```powershell
Copy-Item .env.example .env
```

### 7. Aplicar migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Criar usuário administrador

```bash
python manage.py createsuperuser
```

### 9. Executar o sistema

```bash
python manage.py runserver
```

Acesse:

**Sistema:** http://127.0.0.1:8000/

**Administração:** http://127.0.0.1:8000/admin/

## 🔌 API REST

O VERDANTIS disponibiliza uma API REST para comunicação e integração com outros sistemas.

| Endpoint | Descrição |
|---|---|
| `/api/` | Rotas da API |
| `/api/docs/` | Documentação Swagger |
| `/api/schema/` | Esquema OpenAPI |
| `/admin/` | Painel administrativo |

## 🎯 Objetivos do Projeto

- Digitalizar processos de gestão de resíduos.
- Melhorar o planejamento das operações de coleta.
- Centralizar informações operacionais.
- Facilitar o acompanhamento das solicitações.
- Promover a rastreabilidade dos materiais coletados.
- Disponibilizar indicadores para apoiar decisões.
- Incentivar práticas sustentáveis e a coleta seletiva.

## 🔒 Segurança

O projeto utiliza os mecanismos de autenticação e proteção disponibilizados pelo Django.

Para implantação em ambiente de produção, recomenda-se:

- Configuração de `DEBUG=False`.
- Utilização de chave secreta segura.
- Configuração de HTTPS.
- Revisão das permissões de usuários.
- Configuração de autenticação da API.
- Política de backups e proteção dos dados.

## 👨‍💻 Desenvolvedor

<p align="center">
  <strong>Hallison Assunção</strong>
</p>

<p align="center">
  Desenvolvedor Full Stack | Python | Django | JavaScript
</p>

<p align="center">
  <a href="https://github.com/hallisonassuncao">
    <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" />
  </a>
</p>

---

<h3 align="center">♻️ VERDANTIS</h3>

<p align="center"><strong>Tecnologia a serviço da sustentabilidade.</strong></p>

<p align="center">
<small>Copyright © 2026 Hallison Assunção</small>
</p>

<p align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:14532D,45:16834A,100:064E3B&height=115&section=footer" width="100%" alt="Rodapé verde VERDANTIS">
</p>
