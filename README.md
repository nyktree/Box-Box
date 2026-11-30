# 🔧 Box Box

> Sistema web para organizar o atendimento e a rotina operacional de uma oficina mecânica.

O **Box Box** centraliza clientes, veículos, ordens de serviço, avarias, diagnósticos, peças e relatórios em uma aplicação simples e responsiva. O projeto foi desenvolvido em contexto acadêmico para aplicar conceitos de engenharia de software, modelagem de dados, autenticação, autorização e testes automatizados.

## ✨ Principais recursos

- Autenticação e controle de acesso por perfil: **administrador**, **atendente** e **mecânico**.
- Cadastro e consulta de clientes e seus veículos.
- Ordens com numeração automática no formato `BB-AAAA-NNNN`.
- Acompanhamento da abertura até a entrega ou o cancelamento.
- Registro de avarias, sintomas, diagnósticos, causas e severidade.
- Sugestões de causas e peças com base na categoria da avaria.
- Cadastro de peças, estoque informativo e associação de itens à ordem.
- Histórico de status com responsável, data e observação.
- Filtros e exportação de relatórios em **CSV** e **PDF**.
- Arquivamento, restauração e exclusão definitiva controlada pela lixeira.
- Dashboard com informações reais da operação.

## 🧰 Tecnologias

| Camada | Tecnologia |
|---|---|
| Backend | Python 3.12+ e Django 5.2 LTS |
| Banco de dados | SQLite e Django ORM |
| Interface | Django Templates, HTML5, CSS3 e JavaScript |
| Relatórios | CSV nativo e ReportLab para PDF |
| Qualidade | `django.test`, banco temporário e `manage.py check` |

## 🛠️ Como o projeto foi projetado

O sistema é um **monólito modular** baseado no padrão **Model–Template–View (MTV)** do Django. Cada aplicação representa uma área do negócio e possui seus próprios modelos, formulários, rotas, views e testes.

```text
Navegador
    │
    ▼
URLs → Views/Formulários → Regras de domínio → Models/ORM → SQLite
    │
    └────────────────────→ Templates → HTML/CSS/JavaScript
```

As regras mais importantes não ficam nos templates. Transições e reabertura de ordens são concentradas em `services/domain.py`; sugestões ficam em `services/suggestions.py`; e arquivamento, restauração e exclusão ficam em `trash/services.py`. Operações sensíveis utilizam transações de banco para preservar a consistência dos dados.

### Decisões de projeto

- **Módulos por domínio:** separa contas, clientes, oficina, relatórios e lixeira.
- **Autorização por grupos:** as permissões refletem as responsabilidades reais de cada perfil.
- **Integridade de histórico:** relacionamentos importantes usam `PROTECT`, evitando apagar dados que ainda possuem dependências.
- **Exclusão segura:** registros são primeiro desativados ou arquivados; a exclusão definitiva é restrita.
- **Rastreabilidade:** toda alteração de status gera um registro com ator e data.
- **Instalação reproduzível:** dependências, migrations e dados demonstrativos são criados por comandos versionados.

## 👥 Perfis de acesso

| Perfil | Responsabilidades principais |
|---|---|
| Administrador | Acesso integral, gestão de usuários, reabertura de ordens e exclusão definitiva. |
| Atendente | Cadastro de clientes e veículos, abertura de ordens e registro da entrega. |
| Mecânico | Atualização técnica das ordens atribuídas, diagnósticos, avarias e peças. |

O fluxo de status aceita apenas transições válidas. Uma ordem pronta exige diagnóstico ou observação técnica, e ordens entregues ou canceladas precisam ser reabertas por um administrador antes de novas alterações.

## 🚀 Instalação e execução

### Pré-requisitos

- Python 3.12 ou superior.
- `pip`, incluído nas instalações atuais do Python.
- Windows, Linux ou macOS.

### Instalação manual

```bash
git clone <URL-DO-REPOSITORIO>
cd box-box
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# Linux ou macOS
source .venv/bin/activate
```

Instale as dependências, prepare o banco e inicie a aplicação:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Acesse [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

### Inicialização rápida no Windows

Execute `run-boxbox.bat`. O inicializador cria o ambiente virtual quando necessário, instala as dependências, aplica as migrations e inicia o servidor sem apagar os cadastros existentes.

## 🔐 Usuários demonstrativos

| Perfil | Usuário | Senha |
|---|---|---|
| Administrador | `admin` | `boxbox123` |
| Atendente | `atendente` | `boxbox123` |
| Mecânico | `mecanico` | `boxbox123` |

As contas e os demais dados fictícios são criados por `python manage.py seed_demo`. O comando é idempotente e pode ser executado novamente sem duplicar a base demonstrativa.

> [!WARNING]
> Essas credenciais servem apenas para desenvolvimento e demonstração. Altere-as antes de disponibilizar o sistema em outro ambiente.

## 🧪 Testes e qualidade

A suíte utiliza o framework de testes do Django e cria um banco temporário isolado, portanto não altera o `db.sqlite3` de desenvolvimento.

| Tipo | O que é verificado |
|---|---|
| Unitários | Normalização de placas, formulários, permissões, sugestões, validações e transições de status. |
| Integração | Relações do ORM, numeração de ordens, histórico, seed, lixeira e exportadores CSV/PDF. |
| Funcionais | Login, dashboard, telas, filtros e ações permitidas para cada perfil. |
| Contratos de UI | Navegação, componentes responsivos e requisitos básicos de acessibilidade. |
| Regressão | Ordens finalizadas, escopo de relatórios, histórico dos veículos e erros corrigidos anteriormente. |
| Bootstrap/documentação | Estrutura mínima, inicialização, runner do Windows e arquivos documentais. |

Execute todas as verificações com:

```bash
python manage.py test -v 2
python manage.py check
```

Para testar uma área isoladamente:

```bash
python manage.py test services.tests -v 2
python manage.py test accounts.tests -v 2
python manage.py test reports.tests -v 2
```

Os testes estão distribuídos da seguinte forma:

- `accounts/tests/`: usuários, permissões e ações por perfil.
- `customers/tests/`: clientes, veículos e seus relacionamentos.
- `services/tests/`: ordens, status, reabertura, avarias, sugestões e peças.
- `reports/tests/`: filtros, permissões e arquivos CSV/PDF.
- `trash/tests/`: arquivamento, restauração e exclusão.
- `core/tests/`: dashboard, seed, inicialização, interface, documentação e regressões gerais.

### Roteiro de teste manual

1. Entre como atendente, cadastre um cliente e um veículo e abra uma ordem.
2. Entre como mecânico, registre avaria, diagnóstico e peças e avance o status.
3. Retorne como atendente, conclua a entrega e confira o histórico.
4. Entre como administrador, consulte relatórios, exporte CSV/PDF e teste a lixeira.

## 🗂️ Estrutura do projeto

```text
box-box/
├── accounts/       # usuários, grupos e permissões
├── boxbox/        # configurações e rotas centrais
├── core/          # dashboard e dados demonstrativos
├── customers/     # clientes e veículos
├── reports/       # filtros e exportações
├── services/      # ordens, avarias, diagnósticos e peças
├── trash/         # arquivamento, restauração e exclusão
├── templates/     # páginas HTML organizadas por aplicação
├── static/        # CSS, JavaScript e imagens
├── docs/          # requisitos, arquitetura, banco e diagramas
├── manage.py      # interface de comandos do Django
└── requirements.txt
```

Uma descrição arquivo a arquivo está em [`docs/project-structure.md`](docs/project-structure.md).

## ⚙️ Configuração

O projeto funciona localmente sem arquivo `.env`. Para outros ambientes, use `.env.example` como referência e defina:

| Variável | Finalidade | Padrão local |
|---|---|---|
| `DJANGO_SECRET_KEY` | Chave criptográfica da aplicação | chave somente para desenvolvimento |
| `DJANGO_DEBUG` | Ativa o modo de depuração (`1` ou `0`) | `1` |
| `DJANGO_ALLOWED_HOSTS` | Hosts aceitos, separados por vírgula | `127.0.0.1,localhost,testserver` |

O banco `db.sqlite3` é criado por `python manage.py migrate` e não deve ser versionado. As alterações de estrutura ficam registradas nas migrations de cada aplicação.

## 📖 Documentação complementar

- [Requisitos](docs/requirements.md): requisitos funcionais e não funcionais.
- [Arquitetura](docs/architecture.md): arquitetura e padrões adotados.
- [Banco de dados](docs/database.md): entidades, relacionamentos e integridade.
- [Testes](docs/testing.md): estratégia e resultados de testes.
- [Limitações](docs/limitations.md): limitações conhecidas e escopo.
- [Diagramas UML](docs/uml/): diagramas do sistema.
- [Plano de estudo](estudoplano/README.md): roteiro de estudo e apresentação.
- [Publicação no PythonAnywhere](docs/pythonanywhere.md): guia de implantação.

## 📌 Escopo e limitações

O Box Box foi projetado para uma única oficina e para fins acadêmicos. O estoque é informativo e não possui baixa automática, compras ou fornecedores. As sugestões são determinísticas — não utilizam inteligência artificial — e o sistema não inclui emissão fiscal, pagamentos ou integrações externas. Para uso concorrente em produção, recomenda-se migrar para PostgreSQL e revisar segurança, auditoria, recuperação de senha e implantação.

---

Desenvolvido como projeto acadêmico de gestão de oficina mecânica.
