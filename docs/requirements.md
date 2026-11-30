# Requisitos do sistema

## 1. Visão e escopo

O Box Box é uma aplicação web acadêmica para uma única oficina mecânica. Seu objetivo é concentrar o atendimento, o histórico dos veículos e o acompanhamento de ordens de serviço, preservando autoria e relacionamentos importantes.

Não fazem parte do escopo atual: emissão fiscal, pagamentos, compras, fornecedores, baixa automática de estoque, múltiplas filiais, integrações externas e diagnóstico por inteligência artificial.

## 2. Atores

| Ator | Responsabilidade |
|---|---|
| Administrador | Gerencia usuários e toda a operação; reabre ordens; restaura qualquer tipo arquivável; exclui definitivamente. |
| Atendente | Gerencia clientes, veículos e catálogo de peças; abre, edita, arquiva e entrega ordens; restaura itens operacionais permitidos. |
| Mecânico | Consulta cadastros e relatórios; altera dados técnicos, avarias, peças usadas e status somente nas ordens atribuídas. |
| Usuário não autenticado | Acessa apenas a tela de login. |

Superusuários recebem as capacidades administrativas. Um usuário operacional deve pertencer a um dos grupos `Administrador`, `Atendente` ou `Mecânico`.

## 3. Requisitos funcionais

| ID | Requisito | Situação atual |
|---|---|---|
| RF01 | Autenticar e encerrar a sessão de usuários. | Implementado |
| RF02 | Criar, editar, listar e arquivar usuários, atribuindo um perfil. | Implementado; somente administrador |
| RF03 | Criar, editar, pesquisar, consultar e arquivar clientes. | Implementado |
| RF04 | Criar, editar, pesquisar, consultar e arquivar veículos vinculados a clientes. | Implementado |
| RF05 | Exibir no veículo seu histórico de ordens, avarias e peças. | Implementado |
| RF06 | Abrir ordens associadas a veículo, atendente e mecânico opcional. | Implementado |
| RF07 | Gerar número público anual no formato `BB-AAAA-NNNN`. | Implementado |
| RF08 | Pesquisar e filtrar ordens, agrupando-as por cliente. | Implementado |
| RF09 | Editar uma ordem conforme o perfil e o vínculo do mecânico. | Implementado |
| RF10 | Registrar avarias, sintomas, diagnóstico, causa, severidade e resolução. | Implementado |
| RF11 | Sugerir causas pela categoria e ordená-las por prioridade e confirmações. | Implementado |
| RF12 | Manter catálogo de peças e registrar peças utilizadas com quantidade e preço. | Implementado |
| RF13 | Controlar transições de status e registrar seu histórico. | Implementado |
| RF14 | Bloquear alterações em ordens entregues ou canceladas. | Implementado |
| RF15 | Permitir reabertura administrativa com justificativa. | Implementado |
| RF16 | Filtrar relatórios por período, status, placa, cliente e mecânico. | Implementado |
| RF17 | Exportar o resultado filtrado em CSV e PDF. | Implementado |
| RF18 | Arquivar e restaurar usuários, clientes, veículos, peças e ordens. | Implementado |
| RF19 | Permitir exclusão definitiva administrativa quando a integridade permitir. | Implementado |
| RF20 | Exibir dashboard com busca, ordens ativas e contagens por status. | Implementado |
| RF21 | Criar dados demonstrativos de maneira idempotente. | Implementado |

## 4. Regras de negócio

### RN01 — identidade e autoria

Cada ordem possui número único gerado no servidor. A sequência é controlada por ano e protegida por transação. O atendente de abertura é sempre o usuário autenticado, nunca um valor aceito do navegador.

### RN02 — status permitidos

- Aberta → Aguardando diagnóstico ou Cancelada.
- Aguardando diagnóstico → Aguardando peças, Em manutenção ou Cancelada.
- Aguardando peças → Em manutenção ou Cancelada.
- Em manutenção → Aguardando peças, Pronta para entrega ou Cancelada.
- Pronta para entrega → Entregue ou Em manutenção.
- Entregue e Cancelada → sem transição comum.

Para ficar pronta, a ordem precisa conter diagnóstico em alguma avaria ou observação técnica. Ao ser entregue, recebe data de conclusão.

### RN03 — reabertura

Somente administrador ou superusuário pode reabrir uma ordem entregue ou cancelada. A justificativa é obrigatória, o status volta para “Aguardando diagnóstico” e a ação entra no histórico.

### RN04 — mecânico atribuído

O mecânico pode consultar os cadastros gerais, mas só pode modificar dados técnicos e transitar uma ordem atribuída a ele. Nos relatórios, vê somente suas ordens.

### RN05 — arquivamento e exclusão

Arquivar desativa `is_active` ou ativa `is_archived`, preservando o registro original. A lixeira registra tipo, identificador, rótulo, autor e data. Só pode existir um registro ativo de lixeira por objeto. Apenas administrador pode excluir definitivamente, e objetos protegidos por histórico relacionado são preservados.

### RN06 — peças utilizadas

A quantidade precisa ser positiva. O valor unitário é salvo na associação; se omitido na inclusão, usa o preço atual do catálogo. O estoque é informativo e não sofre baixa automática.

## 5. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF01 | Interface em português do Brasil, responsiva e utilizável em desktop e celular. |
| RNF02 | Autenticação, CSRF e autorização verificadas no servidor. |
| RNF03 | Persistência relacional com migrations versionadas e constraints de integridade. |
| RNF04 | Código organizado por domínio em um monólito modular Django. |
| RNF05 | Instalação reproduzível com `requirements.txt`, migrations e seed. |
| RNF06 | Operações críticas de domínio e lixeira executadas em transações. |
| RNF07 | Fluxos críticos protegidos por testes automatizados isolados. |
| RNF08 | Dados históricos não devem desaparecer por exclusões acidentais. |
| RNF09 | A aplicação deve funcionar localmente sem serviços externos. |

## 6. Critérios gerais de aceite

- Uma instalação nova pode migrar o banco, carregar o seed e iniciar apenas com os comandos documentados.
- A navegação e as ações exibidas respeitam o perfil, e URLs diretas também são protegidas.
- Filtros são aplicados antes de exibir ou exportar relatórios.
- Ordens finais não aceitam edição comum.
- A suíte automatizada e o Django system check concluem sem falhas em um ambiente válido.
