# Visão do produto e limites de escopo

Versão documental 0.2. Base: especificação 0.1 e fonte do projeto 23b4e61a2949a20360f512b7edfbd48f9b6804b1. Esta documentação especifica evolução; não declara funcionalidades futuras como entregues.

## Objetivo

Castilho Gestão Escolar será um software de gestão acadêmica para cadastrar a estrutura escolar, registrar aulas e avaliações e acompanhar a evolução dos alunos. A coordenação administra a escola e acompanha todos os seus registros; professores trabalham nas ofertas de disciplina em que atuam. Daniel mantém acesso de proprietário.

O objetivo imediato é organizar as áreas e preparar cadastros e vínculos, preservando o acompanhamento acadêmico que já funciona. Evoluir o projeto existente; não descartar boletins, cálculos, pareceres ou relatórios.

## Como interpretar as decisões

| Marcador | Significado |
|---|---|
| C — Confirmado | Pedido explícito do proprietário ou regra acadêmica já confirmada no projeto |
| P — Proposto | Solução sugerida para cumprir o requisito; não é uma regra institucional aprovada |
| A — Aberto | Informação necessária antes da respectiva funcionalidade |
| V — Verificado | Comportamento ou estrutura identificado na base atual |

Solicitar documentação autoriza registrar propostas, mas não confirma fórmulas ou concessões de acesso que permanecem abertas. As entregas do plano devem manter essa distinção.

## Base atual

V: site estático HTML/CSS/JavaScript; manifesto aponta para `dist/`. Dados de origem incorporados e alterações locais ao navegador. Não há API, banco central nem identidade própria de professor/coordenador.

| Turma de 2026 | Alunos | Disciplinas |
|---|---:|---:|
| 9º ano do Ensino Fundamental | 26 | 19 |
| 1º ano do Ensino Médio | 45 | 23 |
| 2º ano do Ensino Médio | 51 | 23 |
| 3º ano do Ensino Médio | 38 | 22 |

Total verificado: 160 matrículas nas quatro listas. Isso não autoriza deduplicar pessoas entre listas por nome. A base inclui notas, registros SN/NC, justificativas, pareceres, intervenções, fechamentos, relatórios, importações e cópias portáteis. Cadastros completos e diário de aulas ainda serão acrescentados.

## Escopo e sequência

C: criar áreas Coordenação e Professor com navegação própria. Por enquanto, ambas são modos de trabalho do único proprietário; não são dois logins.

C: coordenação cadastra turmas, alunos, professores e disciplinas. O projeto prevê escola, ano letivo, responsáveis e matrículas para dar contexto e preservar histórico.

C: professor registra aulas e notas e consulta relatórios pertinentes. Coordenação acompanha esses registros na própria escola.

P: registrar necessidade/autorização de reposição, autoria e correções como processos rastreáveis. Reutilizar o motor de notas existente em ambas as áreas.

C: futuras escolas têm dados e configurações próprios; o Algoritmo permanece preservado. P: usar vínculos institucionais para acumular funções em escolas diferentes.

## Fora da entrega inicial

- Contas e permissões reais por profissional: fase posterior, antes de compartilhar dados por função.
- Portal de alunos/responsáveis, mensalidades, cobrança, folha, cursos pagos e venda de videoaulas.
- Aplicativo móvel nativo, notificações por WhatsApp/e-mail e geração automática de horários.
- Controle de presença individual: decisão A, independente do diário de conteúdo.
- Fórmula de aprovação após prova final: A; manter registros manuais.

Esses itens não se tornam requisitos por aparecerem como possibilidades. Pedidos novos devem ter especificação própria e impacto no plano.

## Resultados esperados

Um percurso completo para coordenação cadastrar turma, alunos, disciplinas e professores; outro para o professor lançar uma aula, notas e pareceres. Os relatórios leem a mesma base, com escopo contextual explícito. Um dado é registrado uma vez, e não copiado manualmente entre as duas áreas.

## Invariantes de preservação

1. Alternar área não altera nenhum dado acadêmico.
2. Regra nova não recalcula anos encerrados sem operação explícita e revisável.
3. Ausência de dado não é zero nem prova de ausência.
4. Inativar aluno/professor não apaga os seus registros anteriores.
5. Importação mantém origem e permite revisar correspondências e conflitos.
6. Seleção de área e filtros no navegador não são mecanismos de segurança.
