# Testes e qualidade

## 1. Estratégia

A suíte usa `django.test` com banco temporário, sem modificar o `db.sqlite3` local.

- **Unitários:** funções, validações e regras pequenas.
- **Integração:** ORM, relações, transações, seed e exportadores.
- **Funcionais:** rotas, templates, permissões e fluxos no cliente Django.
- **Contratos:** estrutura, documentação, runner e interface.
- **Regressão:** problemas críticos já corrigidos.

## 2. Inventário atual

Há **55 métodos de teste**:

| Área | Quantidade | Cobertura principal |
|---|---:|---|
| `accounts` | 10 | perfis, capacidades, usuários, 403 e marca |
| `core` | 11 | bootstrap, dashboard, seed, runner, UI, documentação e regressões |
| `customers` | 7 | validação, arquivamento, placas, veículos e histórico |
| `reports` | 5 | escopo por perfil, CSV e PDF |
| `services` | 18 | ordens, status, reabertura, agrupamento, peças e identidade |
| `trash` | 4 | auditoria, restauração, exclusão e permissões |
| **Total** | **55** | |

A contagem descreve o código nesta atualização; o resultado deve ser confirmado executando a suíte.

## 3. Cobertura funcional

### Autorização

- perfis, anônimo, superusuário e múltiplos grupos;
- bloqueio de URL direta e página 403;
- mecânico não atribuído sem alteração técnica;
- relatório do mecânico limitado às próprias ordens;
- atendente operacional sem exclusão administrativa.

### Domínio

- placa normalizada/única;
- número e histórico de status;
- transição inválida;
- diagnóstico/nota antes de “Pronta”;
- bloqueio de ordem final;
- reabertura com justificativa;
- snapshot de preço, quantidade e prioridade de sugestões.

### Persistência, UI e exportação

- seed idempotente;
- arquivamento, restauração e exclusão;
- ordens arquivadas fora da operação;
- dashboard e veículos do cliente;
- ordens agrupadas após filtros;
- navegação e botão móvel acessível;
- CSV UTF-8 e PDF vazio válido.

## 4. Execução

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test -v 2
python manage.py check
```

Execução por área:

```bash
python manage.py test accounts.tests -v 2
python manage.py test customers.tests -v 2
python manage.py test services.tests -v 2
python manage.py test reports.tests -v 2
python manage.py test trash.tests -v 2
python manage.py test core.tests -v 2
```

Exemplo focado:

```bash
python manage.py test services.tests.test_service_orders -v 2
```

## 5. Roteiro manual

1. Execute migrations e `seed_demo`.
2. Como atendente, cadastre cliente/veículo e abra uma ordem.
3. Confirme que o atendente é o usuário conectado.
4. Como mecânico atribuído, registre avaria, diagnóstico e peça.
5. Avance até “Pronta”; como atendente, marque “Entregue”.
6. Confirme histórico e bloqueio de alteração.
7. Como administrador, reabra com justificativa.
8. Filtre/exporte relatórios.
9. Arquive/restaure um registro e teste uma exclusão protegida.
10. Repita a navegação essencial em largura móvel.

## 6. Estado desta atualização

Documentação e inventário foram comparados com os testes atuais. A suíte não foi reexecutada porque o `.venv` aponta para um Python removido (`C:\\Python314\\python.exe`) e o PATH contém apenas o alias da Microsoft Store.

Para obter resultado atual, recrie o ambiente com Python 3.12+ e execute a seção 4. O registro histórico “28 testes, zero falhas” foi removido por estar desatualizado.

## 7. Melhorias recomendadas

- cobertura mensurável e limiar mínimo;
- todos os ramos da matriz de status;
- navegador real para JavaScript e responsividade;
- concorrência no banco de produção;
- análise estática, formatação e CI.
