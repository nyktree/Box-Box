# Arquitetura

## 1. Visão geral

O Box Box é um **monólito modular Django 5.2 LTS**, renderizado no servidor e organizado por áreas de negócio. Ele segue o padrão **Model–Template–View (MTV)**:

```text
Cliente HTTP
   │
   ▼
URLs → Views → Forms / regras de domínio → Models / ORM → SQLite
           │
           └──────────────────────────────→ Templates → HTML/CSS/JS
```

Essa abordagem mantém instalação e apresentação simples, sem separar frontend e backend ou exigir serviços adicionais.

## 2. Módulos

| Módulo | Responsabilidade |
|---|---|
| `boxbox` | Configuração, rotas principais, WSGI e ASGI. |
| `core` | Dashboard e comando `seed_demo`. |
| `accounts` | Perfis, autorização, capacidades da interface e usuários. |
| `customers` | Clientes, veículos e histórico do veículo. |
| `services` | Ordens, avarias, sugestões, peças e fluxo de status. |
| `reports` | Escopo, filtros e exportação CSV/PDF. |
| `trash` | Arquivamento genérico, restauração, auditoria e exclusão. |

## 3. Camadas e responsabilidades

### Models e forms

Models representam domínio e persistência. Restrições como unicidade, valores mínimos e relacionamentos protegidos ficam próximas dos dados. Forms definem campos editáveis e validam a entrada. Há formulários diferentes por perfil na edição da ordem.

### Views

Coordenam autenticação, autorização, carregamento de objetos, formulários, mensagens e templates. Consultas operacionais excluem itens arquivados e objetos vinculados a clientes ou veículos inativos.

### Serviços de domínio

- `services/domain.py`: bloqueio de ordens finais, transições e reabertura.
- `services/suggestions.py`: ordenação de sugestões de causa.
- `trash/services.py`: arquivamento, restauração e exclusão transacionais.
- `reports/filters.py`: aplicação centralizada de escopo e filtros.
- `reports/exporters.py`: serialização para CSV e PDF.

### Templates e estáticos

Os templates herdam `templates/base.html`. `accounts.context_processors.role_capabilities` fornece capacidades para a apresentação, mas a proteção real continua nas views e regras de domínio. CSS, JavaScript e imagens ficam em `static/`.

## 4. Autenticação e autorização

O sistema usa `django.contrib.auth`, sessões e grupos. `accounts.permissions.role_required` combina login obrigatório com verificação dos grupos permitidos. Superusuários ignoram a restrição de grupo. Os grupos são garantidos após migrations por `post_migrate`.

Há duas camadas:

1. capacidade global baseada no perfil para permitir a rota;
2. autorização por objeto para confirmar, por exemplo, se o mecânico está atribuído.

Requisições proibidas recebem HTTP 403. Ações mutáveis de arquivamento, restauração, exclusão e reabertura exigem POST e usam CSRF.

## 5. Consistência e transações

`transition_order`, `reopen_order`, `archive_object`, `restore_record` e `permanently_delete` são transacionais. Ordens e sequências anuais são relidas com `select_for_update()` em operações críticas.

A remoção combina desativação lógica, `is_archived`, relações `PROTECT` e `TrashRecord` genérico para auditoria.

## 6. Fluxos principais

### Abertura de ordem

1. Administrador ou atendente acessa o formulário.
2. O formulário aceita veículos ativos e mecânicos ativos.
3. A view define o atendente pelo usuário autenticado.
4. `ServiceOrder.save()` reserva o próximo número do ano.
5. A ordem é persistida e exibida.

### Atualização de status

1. A view carrega uma ordem ativa.
2. `transition_order` valida transição e escopo.
3. Para “Pronta”, exige diagnóstico ou nota técnica.
4. Atualiza ordem e cria `StatusHistory` na mesma transação.

### Relatórios

1. `build_order_queryset` começa com registros operacionais.
2. Para mecânico, restringe pelo responsável.
3. Aplica status, período, placa, cliente e mecânico.
4. O mesmo queryset alimenta tela, CSV e PDF.

## 7. Padrões empregados

- **Service Layer enxuta:** funções para regras que atravessam models/views.
- **Strategy por perfil:** formulários, consultas e ações variam conforme o grupo.
- **Observer:** `post_migrate` garante os grupos.
- **Soft delete com auditoria:** objetos são arquivados antes da exclusão.
- **Snapshot de preço:** `ServicePart.unit_price` preserva o preço usado.

Não existe repositório próprio; o Django ORM já cumpre esse papel no escopo atual.

## 8. Configuração

O ambiente usa `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS`. SQLite é o banco padrão. Consulte [estrutura](project-structure.md), [banco](database.md) e [limitações](limitations.md).
