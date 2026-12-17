---
name: sdd-spec-tasks
description: Produz uma especificação SDD de uma fatia ou, após sua aprovação, tarefas rastreáveis de implementação.
---

# SPEC e Tasks (SDD)

Escolha um modo por resposta. Nunca gere SPEC e tasks juntos; tasks exigem confirmação de que a SPEC está aprovada e questões relevantes resolvidas. Se essa confirmação faltar, pergunte. Peça apenas a referência específica ausente.

## Modo SPEC

Use os trechos relevantes dos documentos macro, as skills pertinentes e o nome da fatia. Cite seções de constitution e architecture, documentação existente, decisões do proprietário e, ao adaptar funcionalidade existente, evidências do código. Distinga comportamento observado de proposta; se houver conflito ou referência ausente, registre-o e peça somente o que faltar. Identifique a fatia no macro; se houver ambiguidade, faça até cinco perguntas. Não invente decisões nem amplie o escopo.

Produza título e referências, seguidos destas oito seções:

1. **Contexto e objetivo:** problema, resultado concreto e fora de escopo.
2. **Personas e cenários:** perfis do macro, ações permitidas e contexto de uso, incluindo dispositivos pertinentes.
3. **Fluxo principal e estados:** sequência e estados relevantes da interface e das entidades, com seu comportamento.
4. **Regras de negócio e variações:** regras atômicas R# com origem, invariantes, validações e variações pertinentes.
5. **Casos de borda e tratamento de erros:** situação, resultado esperado e R# associada; considere falhas e limites pertinentes sem inventar estados ou casos não aplicáveis.
6. **Dados, eventos e contratos:** entradas, saídas e erros por operação em alto nível; identifique persistência, eventos, escopo de acesso e efeitos sobre dados existentes, backups e HTML portátil quando pertinentes. Associe cada erro à regra violada.
7. **Critérios de aceite:** CA# em Dado/Quando/Então, verificáveis e vinculados a R#.
8. **Dúvidas em aberto:** Q# com pergunta, motivo, eventual proposta padrão e indicação de bloqueio quando impedir a entrega.

Premissas podem viabilizar o rascunho, mas devem ser identificadas como não aprovadas. Não transforme hipóteses sobre cálculos, acesso ou dados escolares em comportamento implementado sem validação. Todo termo precisa constar no glossário ou virar questão aberta. Toda regra deve ter critério de aceite e todo critério apontar para regras. Não defina framework ou tabelas salvo se a arquitetura já os fixar. Confira cobertura, erros, fontes e termos antes de entregar para aprovação.

## Modo TASKS

Use a SPEC aprovada e, quando houver código, a estrutura de pastas/camadas. Divida em tarefas pequenas e incrementais que caibam em um ciclo curto de implementação e verificação. Prefira fatias verticais quando entregarem valor com segurança; prepare contratos, dados ou regras isoladamente quando forem dependências reais. Ordene por dependência técnica e prioridade, sem impor uma ordem única de camadas.

Em cada T#, inclua título imperativo, objetivo, dependências, arquivos/camadas, regras R#, critérios CA#, contexto mínimo necessário e condição objetiva de pronto. Quebre tarefas que envolvam mais de uma camada grande ou aproximadamente três a cinco arquivos, quando possível. Não acrescente escopo.

Finalize com matriz R#/CA# → T#, confira cobertura completa, dependências sem ciclos e verificações objetivas. Sugira validar T1 antes de T2. Respeite as instruções de autorização para executar testes.
