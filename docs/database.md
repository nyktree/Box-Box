# Banco de dados

## 1. Tecnologia e evolução

O banco padrão é SQLite. O schema é administrado pelas migrations de cada aplicação; não se deve alterar tabelas manualmente nem depender de um `db.sqlite3` pronto.

```bash
python manage.py migrate
python manage.py showmigrations
```

## 2. Entidades atuais

### Django Auth

O projeto usa `User` e `Group` nativos. Os grupos são Administrador, Atendente e Mecânico. Usuários arquivados têm `is_active=False`.

### Customer

Guarda nome e telefone obrigatórios; documento, e-mail, endereço e observações opcionais; estado ativo e timestamps de criação/alteração.

### Vehicle

Pertence a um cliente protegido por `PROTECT`. A placa é normalizada para letras/números maiúsculos e é única. Ano e quilometragem são positivos; `is_active` controla arquivamento.

### OrderSequence

Mantém um registro por ano, com `year` único e o próximo número disponível. Gera números `BB-AAAA-NNNN`.

### ServiceOrder

Relaciona veículo, atendente e mecânico opcional. Guarda número único, datas, status, quilometragem, reclamação, notas, previsão, valores, conclusão e `is_archived`.

Status: `OPEN`, `WAITING_DIAGNOSIS`, `WAITING_PARTS`, `IN_MAINTENANCE`, `READY`, `DELIVERED` e `CANCELLED`.

### StatusHistory

Registra ordem, status anterior/novo, ator, observação e data. A ordem é apagada em cascata apenas se sua exclusão for possível; o ator é protegido.

### DamageCategory e CauseSuggestion

Uma categoria possui nome único e palavras-chave. Cada sugestão contém causa, explicação e prioridade.

### Damage

Pertence a ordem e categoria. Guarda título, sintoma, diagnóstico, causa estruturada opcional, causa textual, severidade, resolução e timestamps. Severidades: baixa, média, alta e crítica.

### Part

Guarda nome, código único opcional, descrição, quantidade informativa, preço unitário e estado ativo.

### DamagePartSuggestion

Associação única entre categoria de avaria e peça.

### ServicePart

Associa peça a uma ordem e opcionalmente a uma avaria. Quantidade mínima é 1 e preço não pode ser negativo. `total` multiplica quantidade pelo preço salvo.

### TrashRecord

Usa `ContentType` e `GenericForeignKey` para diferentes tipos arquiváveis. Registra objeto, rótulo, autores e datas de arquivamento/restauração e data de exclusão definitiva. Uma constraint condicional impede dois registros ativos para o mesmo objeto.

## 3. Relacionamentos

```text
Customer 1 ── N Vehicle 1 ── N ServiceOrder
                              ├── N StatusHistory
                              ├── N Damage ── 0..1 CauseSuggestion
                              └── N ServicePart ── 1 Part

DamageCategory 1 ── N Damage
DamageCategory 1 ── N CauseSuggestion
DamageCategory N ── N Part (via DamagePartSuggestion)

User 1 ── N ServiceOrder (atendente)
User 0..1 ── N ServiceOrder (mecânico)
User 1 ── N TrashRecord (arquivamento/restauração)
```

O diagrama detalhado está em [`uml/class-diagram.puml`](uml/class-diagram.puml).

## 4. Integridade referencial

| Relação | Comportamento |
|---|---|
| Vehicle → Customer | `PROTECT` |
| ServiceOrder → Vehicle | `PROTECT` |
| ServiceOrder → User | `PROTECT` |
| Damage → DamageCategory | `PROTECT` |
| Damage → CauseSuggestion | `SET_NULL` |
| ServicePart → Damage | `SET_NULL` |
| ServicePart → Part | `PROTECT` |
| Filhos internos da ordem | geralmente `CASCADE` |

Valores monetários usam `DecimalField` e mínimo zero. Placa, número da ordem, ano da sequência, categoria e alguns códigos possuem unicidade.

## 5. Arquivamento e visibilidade

Clientes, veículos, peças e usuários são desativados. Ordens usam `is_archived=True`. Consultas operacionais excluem registros inativos e ordens ligadas a cliente/veículo arquivado.

A lixeira não copia o objeto: registra sua identidade. Restaurar reativa o mesmo registro, preservando chave primária e vínculos.

## 6. Dados demonstrativos e backup

`python manage.py seed_demo` cria ou completa três usuários, um cliente, um veículo, categoria, sugestão, peça e três ordens. Usa `get_or_create` e é idempotente.

Para backup local, pare o servidor e copie `db.sqlite3`. No PythonAnywhere, baixe o arquivo antes de migrations ou atualizações relevantes.
