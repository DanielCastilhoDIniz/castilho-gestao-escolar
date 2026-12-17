# Tarefas de documentação

**Quadro histórico.** O estado inicial era de tarefas pendentes. A sequência DOC-01 a DOC-08 descreve o plano de migração anterior. Para o novo produto, seguir as [etapas vigentes](../../planos/plano-inicial.md#etapas). A existência deste quadro não autoriza criar especificações, tarefas ou código. A numeração é local a este plano e não substitui o backlog histórico em `docs/projeto/`.

| ID | Tarefa | Resultado esperado | Dependência |
| --- | --- | --- | --- |
| DOC-01 | Completar inventário de controles e telas dinâmicas | Rótulos, ações, destinos, contexto, efeitos e modo consulta rastreados no código | Inventário inicial |
| DOC-02 | Conciliar documentação histórica | Divergências e decisões registradas, sem apagar histórico | DOC-01 |
| DOC-03 | Detalhar jornadas | Fluxos e exceções por ator, com questões abertas | DOC-01 |
| DOC-04 | Mapear controles aos módulos | Mapa revisável com funções atuais e propostas separadas | DOC-01, DOC-03 |
| DOC-05 | Detalhar especificação de navegação | Critérios de aceitação, acessibilidade, responsividade e preservação de contexto | DOC-04 |
| DOC-06 | Projetar arquitetura e migração para `src` | Contratos, passos reversíveis e tratamento de `dist` e HTML portátil | DOC-01, DOC-02 |
| DOC-07 | Planejar verificação e operação | Procedimentos com dados fictícios, backups e compatibilidade, sem executar testes | DOC-06 |
| DOC-08 | Preparar tarefas de implementação | Etapas pequenas com dependências e critérios de conclusão | DOC-05, DOC-07 |

Ao concluir uma tarefa, registrar evidência e data; não marcar comportamento como verificado apenas por existir uma função no código. Testes e dependências exigem solicitação explícita do proprietário.

## Acompanhamento de uma fatia

Ao priorizar uma tarefa, indicar no próprio item ou documento vinculado quem responde por ela, a decisão e a SPEC de origem, dependências e o critério observável de conclusão. Durante a execução, manter o estado atual e qualquer impedimento que exija decisão. Ao encerrar, vincular a evidência ou o registro de entrega e apontar verificações pendentes. O [fluxo de governança](../../planos/plano-inicial.md#da-decisão-pedagógica-à-entrega) orienta o nível de detalhe conforme o impacto.
