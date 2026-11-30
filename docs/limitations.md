# Limitações conhecidas

Este documento registra restrições da versão atual, não defeitos ocultos.

## Negócio

- Destinado a uma única oficina; não há filiais ou multiempresa.
- Não existem agenda, aprovação de orçamento, pagamentos, caixa, emissão fiscal ou garantia.
- O estoque é informativo e não sofre baixa automática.
- Não há fornecedores, compras, lotes ou alertas de reposição.
- Sugestões são determinísticas; não são diagnóstico por IA.
- Avarias e peças usadas podem ser adicionadas, mas não têm telas próprias de edição/remoção.
- Não há anexos, fotos, assinatura ou notificações.

## Usuários e auditoria

- Não há convite ou redefinição de senha por e-mail.
- Não há MFA, política local de complexidade ou expiração.
- A auditoria cobre status e lixeira, não todas as edições.
- O banco permite múltiplos grupos; a tela de usuário mantém um perfil.

## Dados e concorrência

- SQLite atende ao uso acadêmico/local, mas limita escrita concorrente e escala.
- A numeração usa transação e `select_for_update`; alta concorrência exige nova validação em PostgreSQL.
- CPF/CNPJ, telefone e chassi não têm validação formal ou unicidade.
- A placa é normalizada e única, mas não valida integralmente formatos brasileiros.
- Não há backup ou recuperação automatizados.

## Relatórios e interface

- O PDF é simples, sem totais, gráficos ou identidade completa da oficina.
- A prévia limita 100 ordens; exportações usam todo o resultado.
- Não há XLSX ou agendamento.
- Os testes de acessibilidade são básicos, não uma auditoria WCAG completa.
- Não há internacionalização além de `pt-br` ou funcionamento offline.

## Implantação e segurança

- Chave local, `DEBUG=1` e validadores de senha vazios não servem para produção.
- Não há HTTPS, cabeçalhos endurecidos, rate limiting, observabilidade ou logs centralizados pré-configurados.
- Produção depende de `collectstatic` e configuração do servidor.
- SQLite no PythonAnywhere é indicado somente para demonstração de baixo volume.

## Próximos passos recomendados

1. Migrar para PostgreSQL e testar concorrência.
2. Endurecer segurança e gerenciamento de segredos.
3. Ampliar auditoria e recuperação de conta.
4. Criar movimentação real de estoque e módulos financeiros quando necessário.
5. Adicionar testes em navegador e auditoria de acessibilidade.
6. Automatizar backup, implantação e monitoramento.
