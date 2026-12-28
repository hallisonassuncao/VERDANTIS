# ♻️ VERDANTIS

### Plataforma Inteligente de Gestão de Resíduos e Coleta Seletiva

\<p align="center">
&#x20; \<strong>Gestão ambiental inteligente, sustentabilidade e eficiência operacional em uma única plataforma.\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white](https://img.shields.io/badge/Django-092E20?style=flat-square\&logo=django\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-003B57?style=flat-square\&logo=sqlite\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/REST_API-009688?style=flat-square&logo=fastapi&logoColor=white](https://img.shields.io/badge/REST_API-009688?style=flat-square\&logo=fastapi\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Swagger-85EA2D?style=flat-square&logo=swagger&logoColor=black](https://img.shields.io/badge/Swagger-85EA2D?style=flat-square\&logo=swagger\&logoColor=black)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Em_Desenvolvimento-2E8B57?style=flat-square](https://img.shields.io/badge/Status-Em_Desenvolvimento-2E8B57?style=flat-square)" />
\</p>

---

## 🌱 Sobre o Projeto

O **VERDANTIS** é uma plataforma web desenvolvida para modernizar e centralizar a gestão de resíduos sólidos e operações de coleta seletiva.

A solução permite organizar unidades geradoras, pontos de coleta, equipes, veículos e solicitações, proporcionando maior controle operacional, rastreabilidade das atividades e acompanhamento de indicadores ambientais.

Com uma interface intuitiva e recursos de gerenciamento integrados, o sistema busca contribuir para operações mais eficientes e práticas sustentáveis.

## 🖥️ Demonstração do Sistema

Conheça as principais interfaces da plataforma VERDANTIS.

### 🔐 1. Tela de Login

Interface de autenticação para acesso à plataforma, com campos de identificação e senha e identidade visual alinhada à proposta ambiental do sistema.

\<p align="center">
&#x20; \<img src="./login.webp" width="100%" alt="Tela de login do VERDANTIS">
\</p>

### 📊 2. Dashboard Principal

Painel inicial com visão geral da plataforma, apresentando informações operacionais e recursos de navegação para acesso aos módulos do sistema.

\<p align="center">
&#x20; \<img src="./02.webp" width="100%" alt="Dashboard principal do VERDANTIS">
\</p>

### 🌱 3. Indicadores Ambientais

Área de acompanhamento dos indicadores relacionados à gestão de resíduos, permitindo visualizar informações importantes para o monitoramento das operações.

\<p align="center">
&#x20; \<img src="./03.webp" width="100%" alt="Indicadores ambientais do VERDANTIS">
\</p>

### 🏢 4. Gestão de Unidades

Módulo destinado ao cadastro, consulta, edição e gerenciamento das unidades geradoras de resíduos.

\<p align="center">
&#x20; \<img src="./04.webp" width="100%" alt="Gestão de unidades geradoras">
\</p>

### 📍 5. Pontos de Coleta

Interface para gerenciamento dos pontos de coleta seletiva, permitindo organizar os locais de recolhimento e suas respectivas unidades.

\<p align="center">
&#x20; \<img src="./05.webp" width="100%" alt="Gerenciamento dos pontos de coleta">
\</p>

### 📋 6. Gestão de Solicitações

Módulo para acompanhamento das solicitações de coleta, com informações sobre unidades, categorias de resíduos, prioridades e situações.

\<p align="center">
&#x20; \<img src="./06.webp" width="100%" alt="Gerenciamento de solicitações de coleta">
\</p>

### 👥 7. Gestão de Equipes

Área destinada ao gerenciamento das equipes operacionais responsáveis pelas atividades de coleta seletiva.

\<p align="center">
&#x20; \<img src="./07.webp" width="100%" alt="Gerenciamento de equipes operacionais">
\</p>

### 🚛 8. Gestão de Veículos

Módulo de gerenciamento da frota utilizada nas operações, permitindo acompanhar os veículos cadastrados e suas respectivas capacidades.

\<p align="center">
&#x20; \<img src="./08.webp" width="100%" alt="Gerenciamento de veículos da frota">
\</p>

---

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

| Tecnologia            | Aplicação                    |
| --------------------- | ---------------------------- |
| Python                | Linguagem principal          |
| Django                | Framework web                |
| Django REST Framework | Desenvolvimento da API       |
| SQLite                | Banco de dados               |
| Swagger / OpenAPI     | Documentação da API          |
| HTML5                 | Estrutura das interfaces     |
| CSS3                  | Estilização e responsividade |
| JavaScript            | Interatividade               |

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
├── login.webp
├── 02.webp
├── 03.webp
├── 04.webp
├── 05.webp
├── 06.webp
├── 07.webp
├── 08.webp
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

- **Sistema:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Administração:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## 🔌 API REST

O VERDANTIS disponibiliza uma API REST para comunicação e integração com outros sistemas.

| Endpoint       | Descrição             |
| -------------- | --------------------- |
| `/api/`        | Rotas da API          |
| `/api/docs/`   | Documentação Swagger  |
| `/api/schema/` | Esquema OpenAPI       |
| `/admin/`      | Painel administrativo |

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

\<p align="center">   \<strong>Hallison Assunção\</strong> \</p>

\<p align="center">   Desenvolvedor Full Stack | Python | Django | JavaScript \</p>

\<p align="center">   \<a href="[https://github.com/hallisonassuncao](https://github.com/hallisonassuncao)">     \<img src="[https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=flat-square\&logo=github\&logoColor=white)" />   \</a> \</p>

---

\<h3 align="center">♻️ VERDANTIS\</h3>

\<p align="center">   \<strong>Tecnologia a serviço da sustentabilidade.\</strong> \</p>

\<p align="center">
&#x20; \<small>Copyright © 2026 Hallison Assunção\</small>
\</p>

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=waving&color=0:14532D,45:16834A,100:064E3B&height=115&section=footer](https://capsule-render.vercel.app/api?type=waving\&color=0:14532D,45:16834A,100:064E3B\&height=115\&section=footer)" width="100%" alt="Rodapé verde VERDANTIS">
\</p>
