# E3 — Diário de aulas (incremento inicial)

Estado: B08–B10 implementadas em 10/12/2026.

## Funções disponíveis

A Coordenação acessa **Diário de aulas** pelo menu. O formulário registra oferta/turma, professor, data, quantidade de aulas, duração de cada aula e conteúdo/atividade. Só aceita oferta ativa com atribuição docente ativa e vigente na data escolhida. Os limites são de 1 a 12 aulas por registro e 1 a 600 minutos por aula.

O painel filtra pelo ano letivo, turma, disciplina e professor e apresenta carga prevista agregada e por turma/disciplina para ofertas ativas, aulas ministradas e saldo. A tabela de encontros mostra data, turma, disciplina, professor, unidade, conteúdo e situação. Impressão e exportação CSV respeitam os filtros selecionados.

Registros podem ser corrigidos com justificativa; o valor anterior, data e motivo ficam na trilha do registro. O cancelamento exige motivo, mantém a ocorrência visível no histórico e exclui suas aulas da soma ministrada. Não há exclusão física do encontro. O acesso continua sendo o do proprietário no navegador; a autoria local não representa autenticação individual.

Os encontros são armazenados em `registry.lessons`, incluídos em backup completo, cópia portátil e fingerprint de cadastros pelo registro escolar. A validação confere referências de oferta/professor, data, quantidade, duração e situação. Cadastros anteriores recebem a coleção vazia por migração compatível.

## Limites da entrega

O painel de carga é anual, por ano selecionado e ofertas ativas; não há fechamento de diário, cálculo automático de reposições ou distribuição de unidades curriculares. A duração é registrada por aula e exibida por encontro; o painel contabiliza unidades de aula, não dias distintos. Datas e horários de início/fim do encontro não são modelados. Esta entrega foi conferida por sintaxe JavaScript e documentação; a suíte automatizada não foi executada.
