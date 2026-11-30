# Documentação do Box Box

Esta pasta descreve a versão atual do sistema. O código-fonte é a referência final quando houver divergência.

## Guia de leitura

| Documento | Conteúdo |
|---|---|
| [Requisitos](requirements.md) | Escopo, atores, requisitos funcionais, não funcionais e regras de negócio. |
| [Arquitetura](architecture.md) | Organização técnica, camadas, segurança e fluxo das requisições. |
| [Banco de dados](database.md) | Entidades, campos, relacionamentos, integridade e ciclo de vida. |
| [Estrutura do projeto](project-structure.md) | Responsabilidade das pastas e dos arquivos principais. |
| [Testes](testing.md) | Estratégia, inventário atual, comandos e roteiro manual. |
| [Limitações](limitations.md) | Restrições conhecidas e melhorias recomendadas. |
| [PythonAnywhere](pythonanywhere.md) | Passo a passo de implantação acadêmica. |
| [UML](uml/) | Diagramas PlantUML de classes, casos de uso, atividade e sequência. |

## Documentos históricos

`superpowers/specs/` e `superpowers/plans/` guardam decisões e planos usados durante a construção. Eles são registros históricos e não substituem a documentação vigente acima.

## Atualização

Ao alterar models, permissões, rotas, fluxo de status, dependências ou implantação:

1. atualize o documento correspondente;
2. revise os diagramas em `uml/`;
3. ajuste os testes documentais quando necessário;
4. execute `python manage.py test -v 2` e `python manage.py check`.
