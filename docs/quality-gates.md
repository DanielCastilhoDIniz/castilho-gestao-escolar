# Princípios de engenharia e critérios de qualidade

Estado: orientação de trabalho aprovada como direção pelo proprietário; detalhes de arquitetura e critérios específicos de cada entrega continuam sujeitos à validação. Aplicar de forma proporcional ao risco e à maturidade do sistema. Referências: [constituição](constitution.md), [arquitetura](architecture.md) e [instruções do projeto](../AGENTS.md).

## Código limpo

- Use nomes claros e consistentes com o glossário. Exemplo: `matricula` representa o vínculo do aluno com a turma, não o próprio aluno.
- Dê a cada função uma responsabilidade compreensível; separe cálculo de efeitos como gravação e atualização da tela quando isso simplificar a mudança. Exemplo: calcular uma média não deve salvar dados por conta própria.
- Expresse regras e casos de ausência explicitamente: nota vazia não é zero. Preserve erros úteis e evite duplicar regras acadêmicas em telas e relatórios.
- Prefira mudanças pequenas e legíveis. Comentários explicam decisões ou restrições não óbvias; não substituem nomes claros. Não refatore código adjacente sem necessidade da tarefa.

## Arquitetura limpa e padrões

- Mantenha regras de negócio independentes de detalhes de interface e armazenamento sempre que uma separação puder ser feita com segurança. Exemplo: a regra de recuperação não deve depender de um elemento HTML.
- Separe apresentação, casos de uso, domínio e acesso a dados gradualmente. A direção das dependências deve proteger regras de negócio de detalhes externos; a estrutura física e os contratos ainda serão decididos.
- Use padrões de projeto apenas quando resolverem um problema concreto. Exemplo: um adaptador para o armazenamento pode isolar `localStorage`, desde que preserve o formato e os comportamentos existentes. Documente o motivo e evite abstrações para uma única necessidade especulativa.
- O sistema compartilhado pretendido precisa de autenticação e autorização por pessoa e escola no lado confiável da aplicação. Ocultar um menu não é autorização. Banco, backend, tecnologias e estratégia de migração continuam decisões abertas.
- Não reescreva a aplicação inteira, nem introduza framework ou backend nesta fase de documentação. Qualquer extração futura deve preservar navegação, impressão, HTML portátil, backups e dados legados.

## Portas de qualidade por camada

Estas portas descrevem evidências esperadas para concluir uma mudança; **não autorizam executar testes ou instalar dependências**. Faça isso somente quando Daniel pedir. Se uma verificação necessária não puder ser executada, registre a limitação e não declare a porta aprovada.

| Área | Conferências a planejar e registrar |
| --- | --- |
| Requisitos | Spec aprovada; regras e critérios de aceite rastreáveis; decisões abertas identificadas. |
| Domínio | Casos normais, limites, ausência versus zero e regras relevantes; resultados preservados em dados históricos. |
| Dados e integração | Chaves e formatos legados, leitura e escrita, validação, migração e recuperação; usar dados fictícios, sem acessar arquivos protegidos. |
| Interface | Fluxo, contexto, estados vazios e erros; operação por teclado, foco e telas pequenas quando aplicável. |
| Relatórios e portabilidade | Conferir filtros, resultados, impressão, backup/restauração e HTML portátil quando afetados. |
| Consultas e painéis por setor | Conferir [independência dos módulos](architecture.md#modularidade-e-consultas-por-setor), escopo, campos da lista, paginação, detalhes sob demanda e custo por página. Registrar limites e medições disponíveis. |
| Segurança futura | Identidade, autorização por operação e isolamento entre escolas em camada confiável, além de tratamento adequado de dados pessoais. |

## Revisão antes de concluir

- [ ] A alteração atende à tarefa e à spec aprovada aplicável, sem ampliar o escopo?
- [ ] Nomes, responsabilidades e dependências estão claros, sem abstração desnecessária?
- [ ] Regras acadêmicas, estado local e formatos existentes foram preservados ou existe plano de migração aprovado?
- [ ] Os efeitos sobre dados, erros, acessibilidade, impressão e portabilidade pertinentes foram identificados?
- [ ] Verificações realizadas e não realizadas estão registradas, com seus limites?
- [ ] Documentação, decisões e riscos foram atualizados quando a mudança os afetou?

Usar a spec, a task e apenas os trechos e skills pertinentes como contexto de cada mudança. Não presumir que uma verificação histórica substitui evidência para uma alteração nova.
