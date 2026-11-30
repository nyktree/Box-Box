# Estrutura do projeto

## 1. Mapa

```text
box-box/
├── accounts/               # usuários, perfis e permissões
├── boxbox/                 # configuração central
├── core/                   # dashboard e seed
├── customers/              # clientes e veículos
├── reports/                # filtros e exportações
├── services/               # ordens, avarias e peças
├── trash/                  # lixeira auditada
├── templates/              # interface HTML
├── static/                 # CSS, JavaScript e imagens
├── docs/                   # documentação vigente e histórica
├── estudoplano/            # material de estudo/apresentação
├── manage.py
├── requirements.txt
├── run-boxbox.bat
└── README.md
```

Pastas locais como `.venv/`, `.git/` e `.worktrees/` são ferramentas de ambiente/controle de versão e não fazem parte da aplicação.

## 2. Raiz e configuração

| Caminho | Função |
|---|---|
| `manage.py` | Executa comandos Django. |
| `requirements.txt` | Fixa Django 5.2.18 e ReportLab 4.5.1. |
| `run-boxbox.bat` | Cria/verifica ambiente, instala, migra e inicia no Windows. |
| `.env.example` | Exemplos de variáveis; não é carregado automaticamente. |
| `boxbox/settings.py` | Apps, middleware, templates, SQLite, idioma, fuso e estáticos. |
| `boxbox/urls.py` | Monta rotas de login, admin e módulos. |
| `boxbox/wsgi.py` / `asgi.py` | Entradas para servidores. |

`settings.py` lê as variáveis diretamente do ambiente. Não há dependência de pacote para arquivos `.env`.

## 3. Convenções de uma app Django

| Arquivo | Responsabilidade |
|---|---|
| `apps.py` | Configuração da aplicação e sinais. |
| `models.py` | Entidades e persistência. |
| `forms.py` | Campos editáveis e validação. |
| `views.py` | Coordenação das requisições. |
| `urls.py` | Rotas do módulo. |
| `admin.py` | Painel administrativo Django. |
| `migrations/` | Histórico do schema. |
| `tests/` | Testes automatizados. |

Nem toda app precisa de todos esses arquivos; relatórios, por exemplo, não persistem entidades próprias.

## 4. Aplicações

### `core/`

- `views.py`: dashboard, busca e contagens de ordens ativas.
- `management/commands/seed_demo.py`: usuários e dados fictícios idempotentes.
- `tests/`: bootstrap, dashboard, seed, runner, UI, documentação e regressões.

### `accounts/`

- `permissions.py`: nomes dos perfis, `user_has_role` e `role_required`.
- `context_processors.py`: capacidades globais usadas nos templates.
- `forms.py` / `views.py`: cadastro, edição, listagem e arquivamento de usuários.
- `apps.py`: cria grupos após migrations.
- `models.py`: não adiciona modelo próprio; usa auth nativo.

### `customers/`

- `models.py`: `Customer`, `Vehicle` e normalização da placa.
- `forms.py`: formulários de clientes e veículos.
- `views.py`: CRUD lógico, buscas, veículos do cliente e histórico do veículo.
- `migrations/`: criação de clientes e posterior inclusão de veículos.

### `services/`

- `models.py`: `OrderSequence`, `ServiceOrder`, `StatusHistory`, avarias, causas e peças.
- `domain.py`: matriz de status, conclusão e reabertura.
- `suggestions.py`: sugestões por prioridade/confirmações.
- `forms.py`: formulário completo e variantes por perfil.
- `views.py`: listas agrupadas, detalhe, ações técnicas, catálogo e arquivamento.
- `migrations/`: schema inicial, sequência anual e arquivamento de ordem.

### `reports/`

- `filters.py`: escopo por usuário e filtros de status, datas, placa, cliente e mecânico.
- `exporters.py`: CSV UTF-8 com BOM e PDF via ReportLab.
- `views.py`: prévia e downloads.
- `models.py`: reservado; não há tabela própria.

### `trash/`

- `models.py`: `TrashRecord` genérico e constraint de registro ativo único.
- `services.py`: operações transacionais.
- `views.py`: visibilidade/restauração por perfil e exclusão administrativa.
- `migrations/`: tabela e constraint.

## 5. Interface

`templates/base.html` define o layout autenticado e inclui `static/css/app.css` e `static/js/app.js`. Há templates por app, além de `registration/login.html` e `403.html`.

Imagens da marca:

- `static/img/boxbox-mark.png`;
- `static/img/favicon.png`.

## 6. Rotas principais

| Prefixo | Módulo |
|---|---|
| `/` | dashboard |
| `/login/` e `/logout/` | autenticação |
| `/usuarios/` | contas |
| `/clientes/` | clientes e veículos |
| `/ordens/` | ordens e peças |
| `/relatorios/` | relatórios |
| `/lixeira/` | lixeira |
| `/admin/` | administração Django |

## 7. Fluxo de leitura do código

Para entender uma funcionalidade:

1. comece em `boxbox/urls.py` e na `urls.py` da app;
2. localize a view;
3. veja form e regras de domínio chamadas;
4. confira models e migrations;
5. veja o template;
6. leia os testes correspondentes.

Para ordens, a sequência recomendada é `services/urls.py` → `views.py` → `forms.py`/`domain.py` → `models.py` → `templates/services/` → `services/tests/`.
