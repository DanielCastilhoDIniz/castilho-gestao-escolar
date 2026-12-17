---
name: sdd-fluxo
description: Localiza a etapa de uma fatia do Castilho, revisa a evidência disponível e registra de onde retomar o desenvolvimento SDD. Use ao iniciar, retomar ou revisar a sequência de trabalho de uma fatia.
---

# Acompanhar o fluxo de desenvolvimento do Castilho

## Quando aplicar

Use em pedidos como “onde paramos no diário?”, “o que falta para especificar reposições?” ou “revise a sequência antes de avançar”. Identifique a fatia e o modo pedido. Em uma consulta de situação, informe o estado com base nos arquivos. Se o pedido for continuar o trabalho, execute o próximo passo autorizado e atualize o ponto de retomada. Uma decisão pedagógica pontual pode ser registrada diretamente no documento de decisões.

Comece pelo [índice](../../docs/README.md), pelo último registro da fatia e pelo [plano de governança](../../docs/planos/plano-inicial.md). Abra apenas as referências necessárias para conferir a etapa. Se a conversa anterior estiver indisponível, use as evidências salvas. Se dois registros divergirem, apresente a divergência e identifique qual decisão ou fonte falta.

## Princípios e invariantes obrigatórias

Antes da primeira SPEC do novo produto, seguir as [etapas de revisão](../../docs/planos/plano-inicial.md#etapas). Revisar documentação, jornadas principais e fluxogramas antes de discutir stack e arquitetura. O código anterior fornece ideias, sem pressupor reaproveitamento de implementação. Uma proposta de prioridade não autoriza avançar diretamente para especificações, tarefas ou código.

**Cada passo aplicável termina em revisão.** Use a sequência abaixo como roteiro da fatia. A pergunta da última coluna indica o que conferir antes de avançar. Ajuste a profundidade ao impacto. Por exemplo, uma alteração de texto no diário pode referenciar a arquitetura vigente e concentrar a revisão na tela afetada.

| Passo | Trabalho e registro | Pergunta de revisão |
| --- | --- | --- |
| 1. Decisão pedagógica | Localize ou registre em [decisões pedagógicas](../../docs/decisoes-pedagogicas.md) quem faz o quê, o padrão e a escolha da escola. | A decisão foi confirmada? O que continua como proposta? |
| 2. Lacunas | Cruze a decisão com a [revisão de lacunas](../../docs/revisao-lacunas-pedagogicas.md) e, quando couber, com o [PPP](../../docs/ppp-cruzamento-e-horarios.md). | Que dúvida muda o resultado desta fatia? Quem pode resolvê-la? |
| 3. Fluxo de trabalho | Na [jornada e no fluxograma](../../docs/jornadas/jornadas-iniciais.md), acompanhe uma ação do primeiro ator até o resultado, incluindo mudança de responsável e exceções relevantes. | Cada ator sabe o que recebe, o que pode fazer e quando sua parte termina? |
| 4. Princípios | Confronte o fluxo com a [constituição](../../docs/constitution.md) e os [critérios de qualidade](../../docs/quality-gates.md). | Que princípio restringe esta mudança, como acesso ao documento ou preservação da frequência observada? |
| 5. Stack e arquitetura | Após revisar as jornadas, comparar alternativas e justificar as escolhas por requisitos, riscos, segurança, custo e operação. Consulte a [arquitetura](../../docs/architecture.md) e as [decisões técnicas](../../docs/projeto/07-decisoes-e-rastreabilidade.md). Identifique capacidade atual, dependências e impacto nos dados. | O desenho sustenta o fluxo e os princípios? Que limite ainda exige investigação? |
| 6. Proposta da fatia | No [plano](../../docs/planos/plano-inicial.md) ou item de trabalho, delimite ator, resultado demonstrável, dependências e o que fica para depois. | Há uma entrega pequena que Daniel pode avaliar? O recorte respeita as decisões anteriores? |
| 7. Navegação e controles | Se houver interface, cruze a jornada com o [mapa atual](../../docs/design/mapa-controles-atual.md) e a [navegação proposta](../../docs/design/navegacao-modulos.md). Identifique entrada, ação, destino, retorno e estados por perfil. | O usuário autorizado chega à ação e entende o resultado? O fluxo preserva turma, aluno e período quando necessário? |
| 8. SPEC e aceite | Ao especificar, use o modo SPEC da [skill de especificações e tarefas](../sdd-spec-tasks/SKILL.md). Relacione cada regra à origem e a um critério observável. | O critério cobre o caso real? Há dúvida que impede aprovar o comportamento? Registre a aprovação de Daniel quando ocorrer. |
| 9. Plano técnico e tarefas | Com a SPEC aprovada, use o modo TASKS para ordenar as [tarefas](../../docs/especificacoes/tasks/README.md) por dependência e ligar regra, aceite e tarefa. | Cada tarefa tem responsável, escopo executável e condição de conclusão? |
| 10. Implementação e entrega | Quando solicitada, execute a tarefa no escopo autorizado. Revise a mudança conforme os critérios de qualidade e registre o resultado em [entregas](../../docs/entregas/). Para publicação autorizada, consulte a [operação](../../docs/operacoes/operacao-local.md). | Que evidência sustenta cada aceite? O que ficou por verificar e quem decide o encaminhamento? |

**Revisão e decisão humana têm funções distintas.** O agente pode conferir coerência, rastreabilidade e evidência e seguir o trabalho já autorizado. Por exemplo, pode achar no documento que a coordenação analisa o atestado. Se faltar definir quem pode ver o comprovante, consulte o responsável de domínio antes de assumir essa permissão. Siga o [AGENTS.md](../../AGENTS.md) para ações no repositório.

**Uma mudança reabre somente as etapas afetadas.** Por exemplo, uma nova permissão de secretaria pode exigir rever a jornada, a arquitetura de acesso, o controle da tela e o aceite. Preserve as decisões de cálculo que continuam válidas. Uma lacuna de outra fatia segue registrada no backlog.

**Deixe um ponto de retomada que outra conversa consiga usar.** Durante a discussão, use o ponto de retomada do documento pedagógico. Para uma fatia priorizada, use o item existente no plano, na SPEC ou na tarefa em andamento e vincule a fonte da decisão. Ao mudar de etapa, atualize esse registro com a data, a revisão feita e a próxima ação. Use “a revisar”, “revisado”, “aguarda decisão” ou “não se aplica”, conforme a evidência. Uma revisão pode concluir que a etapa precisa de correção.

Modelo curto para o registro ou para a resposta de situação:

> **Fatia e data** · **Etapa e estado** · **Fonte ou evidência** · **Conclusão da revisão** · **Próxima ação e responsável**

Exemplo de retomada da justificativa por período: a regra de um único lançamento já consta na seção 6 das decisões pedagógicas. A revisão pode apontar a viabilidade e o custo como pendências técnicas. O próximo passo dessa investigação é identificar onde o diário associa faltas e aulas. O registro da regra, por si só, comprova apenas a decisão pedagógica.

## Armadilhas comuns

- Recomeçar a entrevista ao abrir um chat perde decisões já confirmadas. Confira primeiro a última fonte e pergunte apenas o que continua em aberto.
- Considerar uma proposta de tela como funcionalidade entregue produz um estado incorreto. Identifique o que foi proposto, observado no código ou verificado em uso.
- Abrir um arquivo de revisão por passo dispersa o histórico. Registre a conclusão no artefato que já acompanha a fatia e vincule as fontes.

## Checklist de validação

- A fatia, o passo atual e a fonte da última revisão estão identificados?
- A revisão registrou o resultado, uma correção necessária ou o motivo de a etapa não se aplicar?
- As pendências indicam que decisão ou evidência falta e quem pode fornecê-la?
- É possível retomar com uma próxima ação concreta, respeitando o escopo e as autorizações vigentes?
