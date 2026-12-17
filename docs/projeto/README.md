# Documentação do Castilho Gestão Escolar

> **Conciliação de 17/12/2026.** As sete fontes foram reunidas novamente após a revisão do vocabulário e da [fonte 04](04-areas-fluxos-e-responsabilidades.md#demandas-por-perfil). A versão 0.2 é referência histórica. Consultar o [índice atual](../README.md) e o [controle da auditoria](../auditoria-documental.md#8-controle-dos-22-achados) antes de aproveitar qualquer regra.

Pacote de especificação v0.2 para evolução do projeto existente. Os registros de entregas abaixo descrevem os incrementos E1, E2 e E3; verifique os limites e evidências de cada um. Banco e novas permissões continuam planejados. As partes históricas deste pacote podem divergir do estado atual: consulte também o [guia de desenvolvimento](../DESENVOLVIMENTO.md).

**Leitura em um arquivo:** [Especificação completa](ESPECIFICACAO_COMPLETA.md).

## Documentos e ordem de leitura

| Ordem | Documento | Conteúdo |
|---|---|---|
| 1 | [Visão e escopo](01-visao-e-escopo.md) | Objetivos, base atual, limites e decisões confirmadas |
| 2 | [Requisitos funcionais](02-requisitos-funcionais.md) | Cadastros, aulas, notas, reposições, fechamento, relatórios e qualidade |
| 3 | [Modelo de dados](03-modelo-de-dados.md) | Entidades, campos, identidade, relações e histórico |
| 4 | [Áreas e fluxos](04-areas-fluxos-e-responsabilidades.md) | Navegação, percursos de uso e responsabilidades propostas |
| 5 | [Arquitetura e migração](05-arquitetura-migracao-e-operacao.md) | Módulos, operações, persistência, implantação e evolução para servidor |
| 6 | [Plano e aceitação](06-plano-backlog-e-aceitacao.md) | Etapas E0–E6, tarefas B01–B16 e verificações T01–T16 |
| 7 | [Decisões e rastreabilidade](07-decisoes-e-rastreabilidade.md) | ADRs, perguntas abertas, impacto e ligação entre requisitos e entregas |

A [especificação-base v0.1](../specs/gestao-academica.md) registra os requisitos iniciais e cenários ACE-01 a ACE-12. Este pacote os detalha; não muda as regras acadêmicas confirmadas.

## Primeiro percurso de implementação

B01 e B02: entrada Coordenação/Professor, alternância pelo proprietário e revisão de menu/cabeçalho/rodapé. Conferir preservação de dados antes/depois. Em seguida, B03/B04 formam a estrutura de turma e oferta; B05/B06 acrescentam vínculos docentes e matrículas. O diário depende dessa estrutura.

Não criar usuários ou atribuir turmas a professores por inferência. Não copiar configurações do Algoritmo a novas escolas automaticamente. O backend é decisão posterior e não bloqueia o primeiro percurso.

## Como manter a documentação

Editar os sete documentos fonte; executar `python scripts/build-project-docs.py` a partir da raiz do repositório. O comando valida links Markdown locais e regenera a leitura consolidada. Não editar manualmente o arquivo consolidado.

Na conclusão de uma entrega, registrar implementação e evidência no backlog. Uma tarefa especificada não é uma funcionalidade concluída. Mudanças de regra devem indicar a decisão que as autorizou e seu efeito sobre dados históricos.

## Entregas implementadas

[E1 — Áreas e navegação do proprietário](../entregas/e1-areas-e-navegacao.md): B01 e B02 implementadas, com evidências e limites. [E2a — Anos, turmas, disciplinas e ofertas](../entregas/e2a-cadastros.md): B03 e B04 implementadas. [E2 — Professores, vínculos, alunos e matrículas](../entregas/e2a-cadastros.md): B05–B07 implementadas. [E3 — Diário de aulas](../entregas/e3-diario-de-aulas.md): B08–B10 implementadas; o diário agora registra aulas, mantém correções/cancelamentos auditáveis e compara carga por turma e disciplina.
