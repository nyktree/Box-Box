# Box Box

Sistema web para gestão de oficina mecânica, desenvolvido com Python, Django, SQLite, HTML, CSS e JavaScript.

## Recursos

- Usuários com perfis de administrador, atendente e mecânico.
- Cadastro de clientes e veículos.
- Ordens de serviço, avarias, diagnósticos e peças.
- Histórico de status.
- Relatórios em CSV e PDF.
- Arquivamento e restauração pela lixeira.

## Requisitos

- Python 3.12 ou superior.
- Windows, Linux ou macOS.

## Instalação manual

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
# Windows
.venv\Scripts\activate
```

```bash
# Linux ou macOS
source .venv/bin/activate
```

Instale e prepare o projeto:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Acesse http://127.0.0.1:8000/.

No Windows, também é possível executar `run-boxbox.bat`.

## Usuários demonstrativos

| Perfil | Usuário | Senha |
|---|---|---|
| Administrador | `admin` | `boxbox123` |
| Atendente | `atendente` | `boxbox123` |
| Mecânico | `mecanico` | `boxbox123` |

Os usuários são criados pelo comando `python manage.py seed_demo`.

## Configuração

O projeto funciona localmente sem arquivo `.env`. Para outras instalações, use `.env.example` como referência e configure as variáveis no ambiente.

O banco `db.sqlite3` é criado por `python manage.py migrate` e não deve ser enviado ao repositório.



## Pastas principais

- `.git/`: histórico e controle de versões do Git.
- `.venv/`: ambiente Python isolado com as bibliotecas instaladas.
- `.worktrees/`: cópias auxiliares do projeto usadas pelo Git.
- `boxbox/`: configurações gerais do Django.
- `core/`: página inicial e dados de demonstração.
- `accounts/`: usuários, perfis e permissões.
- `customers/`: clientes e veículos.
- `services/`: ordens de serviço, avarias e peças.
- `reports/`: relatórios e exportações.
- `trash/`: lixeira, restauração e exclusão.
- `templates/`: páginas HTML do sistema.
- `static/`: estilos, JavaScript e imagens.

## Arquivos da raiz

- `manage.py`: executa comandos do Django.
- `README.md`: apresentação e instruções do projeto.
- `requirements.txt`: bibliotecas Python necessárias.
- `run-boxbox.bat`: inicia o sistema facilmente no Windows.

## Padrão das áreas Django

Alguns nomes se repetem nas pastas:

- `__init__.py`: identifica a pasta como módulo Python.
- `apps.py`: registra a área no Django.
- `models.py`: define os dados armazenados.
- `views.py`: controla páginas e ações.
- `urls.py`: define os endereços da área.
- `forms.py`: define e valida formulários.
- `admin.py`: configura o painel administrativo.
- `migrations/`: histórico das mudanças no banco.
- `tests/`: testes automáticos.

## `boxbox/` — configuração central

- `settings.py`: banco, idioma, segurança e aplicativos.
- `urls.py`: reúne as rotas principais.
- `wsgi.py`: entrada para servidores web tradicionais.
- `asgi.py`: entrada para servidores assíncronos.
- `__init__.py`: identifica o projeto Python.

## `core/` — parte geral

- `views.py`: monta o dashboard.
- `urls.py`: endereço da página inicial.
- `apps.py`: configuração da área.
- `management/`: comandos administrativos personalizados.
- `management/commands/seed_demo.py`: cria usuários e dados de demonstração.
- `migrations/`: espaço para mudanças de banco.
- `tests/test_dashboard.py`: testa o dashboard.
- `tests/test_seed_demo.py`: testa os dados de demonstração.
- `tests/test_local_runner.py`: testa o inicializador do Windows.
- `tests/test_ui_contracts.py`: verifica regras da interface.
- `tests/test_bootstrap.py`: testa a preparação inicial.
- `tests/test_documentation_contract.py`: confere a documentação.
- `tests/test_final_review_regressions.py`: evita o retorno de erros já corrigidos.

## `accounts/` — usuários e permissões

- `models.py`: dados adicionais dos usuários.
- `forms.py`: formulários para gerenciar usuários.
- `views.py`: telas de usuários.
- `urls.py`: endereços dessas telas.
- `permissions.py`: regras de acesso por perfil.
- `context_processors.py`: disponibiliza permissões para as páginas.
- `admin.py`: usuários no painel administrativo.
- `apps.py`: configuração da área.
- `migrations/`: mudanças do banco relacionadas a usuários.
- `tests/test_user_management.py`: testa o gerenciamento de usuários.
- `tests/test_permissions.py`: testa permissões.
- `tests/test_role_actions.py`: testa ações de cada perfil.

## `customers/` — clientes e veículos

- `models.py`: cadastro de clientes e veículos.
- `forms.py`: formulários de clientes e veículos.
- `views.py`: listagem, cadastro e detalhes.
- `urls.py`: endereços da área.
- `admin.py`: clientes e veículos no painel administrativo.
- `apps.py`: configuração da área.
- `migrations/0001_initial.py`: cria a estrutura inicial de clientes.
- `migrations/0002_vehicle.py`: adiciona os veículos.
- `tests/test_customers.py`: testa clientes.
- `tests/test_vehicles.py`: testa veículos.
- `tests/test_customer_detail_vehicles.py`: testa os veículos exibidos no cliente.

## `services/` — ordens de serviço

- `models.py`: ordens, avarias, peças e históricos.
- `forms.py`: formulários da oficina.
- `views.py`: telas e ações das ordens.
- `urls.py`: endereços da área.
- `domain.py`: regras de status e reabertura.
- `suggestions.py`: sugestões relacionadas às avarias.
- `admin.py`: dados da oficina no painel administrativo.
- `apps.py`: configuração da área.
- `migrations/0001_initial.py`: cria as tabelas iniciais.
- `migrations/0002_ordersequence.py`: adiciona a numeração das ordens.
- `migrations/0003_serviceorder_is_archived.py`: adiciona o arquivamento.
- `tests/test_service_orders.py`: testa as ordens.
- `tests/test_order_views.py`: testa as telas das ordens.
- `tests/test_order_customer_groups.py`: testa o agrupamento por cliente.
- `tests/test_parts.py`: testa as peças.
- `tests/test_attendant_parts.py`: testa as ações do atendente sobre peças.
- `tests/test_suggestions.py`: testa sugestões.
- `tests/test_reopening.py`: testa a reabertura de ordens.
- `tests/test_archive_identity.py`: testa a identificação de itens arquivados.

## `reports/` — relatórios

- `views.py`: página e ações dos relatórios.
- `urls.py`: endereços da área.
- `filters.py`: filtra as ordens pesquisadas.
- `exporters.py`: gera arquivos CSV e PDF.
- `models.py`: estrutura reservada para dados da área.
- `admin.py`: configuração administrativa.
- `apps.py`: configuração da área.
- `migrations/`: espaço para mudanças do banco.
- `tests/test_exporters.py`: testa CSV e PDF.
- `tests/test_permissions.py`: testa quem pode acessar relatórios.

## `trash/` — lixeira

- `models.py`: registra itens enviados à lixeira.
- `services.py`: arquiva, restaura e exclui.
- `views.py`: controla a tela da lixeira.
- `urls.py`: endereço da lixeira.
- `apps.py`: configuração da área.
- `migrations/0001_initial.py`: cria a lixeira.
- `migrations/0002_trashrecord_unique_active_trash_object.py`: evita registros ativos duplicados.
- `tests/test_services.py`: testa arquivamento, restauração e exclusão.

## `templates/` — páginas do sistema

- `base.html`: estrutura comum de todas as páginas.
- `403.html`: aviso de acesso negado.
- `registration/login.html`: tela de login.
- `core/dashboard.html`: painel inicial.
- `accounts/user_list.html`: lista de usuários.
- `accounts/user_form.html`: cadastro e edição de usuários.
- `customers/customer_list.html`: lista de clientes.
- `customers/customer_form.html`: formulário de cliente.
- `customers/customer_detail.html`: detalhes do cliente.
- `customers/vehicle_list.html`: lista de veículos.
- `customers/vehicle_form.html`: formulário de veículo.
- `customers/vehicle_detail.html`: detalhes do veículo.
- `services/order_list.html`: lista de ordens.
- `services/order_form.html`: formulário de ordem.
- `services/order_detail.html`: detalhes e histórico da ordem.
- `services/damage_form.html`: formulário de avaria.
- `services/part_list.html`: lista de peças.
- `services/part_form.html`: formulário de peça.
- `services/service_part_form.html`: associa uma peça à ordem.
- `reports/index.html`: filtros e exportação de relatórios.
- `trash/list.html`: itens arquivados na lixeira.

## `static/` — aparência e comportamento

- `css/app.css`: cores, tamanhos e aparência.
- `js/app.js`: interações executadas no navegador.
- `img/boxbox-mark.png`: marca visual do Box Box.
- `img/favicon.png`: ícone exibido na aba do navegador.
