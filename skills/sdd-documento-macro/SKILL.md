---
name: sdd-documento-macro
description: Rascunha ou revisa documentos macro SDD antes de especificações de funcionalidades, registrando decisões pendentes.
---

# Documento Macro (SDD)

Use para rascunhar ou revisar constitution, architecture ou um mapa macro do sistema. Entenda o objetivo, usuários e problema; se o escopo estiver aberto, faça até cinco perguntas sobre decisões estruturais relevantes. Não invente decisões de negócio.

Organize o rascunho, de forma enxuta, com: objetivo e contexto; glossário e entidades centrais; perfis e limites de acesso; fluxo principal com responsável e entidades em cada etapa; fora do MVP; premissas de dados, segurança e qualidade; decisões em aberto com opções e impacto de adiar; e fatias de entrega sugeridas.

Marque cada decisão não tomada com `⚠️ DECISÃO:` e consolide-a na seção de decisões abertas. Diferencie comportamento existente de proposta. Se Daniel pedir constitution e architecture separados, divida princípios e glossário do desenho técnico; caso contrário, entregue um documento único e acrescente módulos e stack apenas quando definidos.

Em revisão, identifique inconsistências de termos, permissões e responsáveis antes de propor texto. Confira que os termos do fluxo estão no glossário, cada passo tem responsável, fora do MVP está preenchido, as decisões estão consolidadas e não há detalhe de tela ou endpoint. Entregue o rascunho para validação e pare: não crie specs nessa etapa.
