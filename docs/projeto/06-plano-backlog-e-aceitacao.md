# Plano de execução, backlog e critérios de aceitação

Estado deste documento: planejamento. Nenhuma tarefa abaixo deve ser marcada como implementada só porque foi especificada.

## Sequência e dependências

| Etapa | Entrega revisável | Dependência | Saída obrigatória |
|---|---|---|---|
| E0 | Pacote de especificação | Base atual | Acordos/propostas/abertos identificados e rastreáveis |
| E1 | Áreas e estrutura visual | E0 | Alternar sem alterar dados; todas as funções antigas continuam acessíveis |
| E2 | Cadastros e vínculos | E1 + mapa de identidade | Cadastrar turma/aluno/docente e vínculos pelos formulários; legado preservado |
| E3 | Diário de aulas | Ofertas e vínculos de E2 | Registrar/corrigir aula, conferir carga e imprimir diário |
| E4 | Integração acadêmica | Matrículas/ofertas de E2; diário E3 para relatório integrado | Notas/pareceres/pendências usam contexto consistente e mesmas regras |
| E5 | Calendário e novos formatos | Política aprovada para cada novo formato | Configurar período sem alterar 2026; cálculos/importação/relatórios coerentes |
| E6 | Banco e autenticação | ADR de backend; base migrável e testes de escopo | Operação central, restauração comprovada e isolamento de usuários/escolas |

Preparação arquitetural de E6 acontece desde E2, mas não exige introduzir contas na experiência inicial. Antes de uso por outros profissionais, E6 precisa estar pronta. Não inventar prazos sem estimar as tarefas sobre a base real.

## Backlog de entregas completas

| Tarefa | História de uso | Dependências | Verificação principal |
|---|---|---|---|
| B01 | Como proprietário, escolho Coordenação ou Professor e alterno | E0 | ACE-01, T01 |
| B02 | Como operador, navego com menu recolhível, contexto único e rodapé curto | B01 | UI-01 a UI-10, T02 |
| B03 | Como coordenador, cadastro ano e turma preservando os anteriores | B01 | CAD-01, T03 |
| B04 | Como coordenador, cadastro disciplina e sua oferta na turma | B03 | CAD-02, T04 |
| B05 | Como coordenador, cadastro professor e atribuo oferta com vigência | B04 | CAD-03, ACE-04, T05 |
| B06 | Como coordenador, cadastro aluno/responsáveis e sua matrícula | B03 | CAD-04/07, ACE-02/03, T06 |
| B07 | Como coordenador, transfiro/inativo sem perder histórico | B05/B06 | CAD-05/06, ACE-05, T07 |
| B08 | Como professor, registro encontro e unidades ministradas | B05 | DIA-01 a DIA-05, ACE-06, T08 |
| B09 | Como professor, corrijo/cancelo aula com rastreabilidade | B08 | DIA-06/08, T09 |
| B10 | Como coordenador, comparo carga prevista e ministrada | B08/B09 | DIA-07, REL-01/02, T10 |
| B11 | Como professor, lanço resultado/parecer na matrícula correta | B04/B06; compatibilidade com legado | NOT-01 a NOT-10, ACE-07/08, T11 |
| B12 | Como coordenador, confiro e fecho notas com ata | B11 | FEC-01 a FEC-06, ACE-09, T12 |
| B13 | Como operador, imprimo/exporto o escopo completo filtrado | B10/B11 | REL-01 a REL-07, ACE-10, T13 |
| B14 | Como coordenador, configuro calendário e novo formato de período | Política e decisões pertinentes | E5, T14 |
| B15 | Como proprietário, migro uma cópia e valido restauração | B03–B13 + ADR-04 | MIG-01 a MIG-07, ACE-12, T15 |
| B16 | Como usuário autenticado, acesso somente escopo autorizado | B15 + decisões de papéis | ARQ-05 a ARQ-09, ACE-11, T16 |

Dependências permitem trabalho técnico independente, mas cada entrega deve ser revisável por percurso completo. Não criar todos os menus com páginas vazias e anunciar os módulos como prontos.

## Cenários de aceitação detalhados

| Teste | Dado / Quando | Resultado esperado |
|---|---|---|
| T01 | Base do Algoritmo com notas/pareceres/fechamentos; alternar áreas | Dados acadêmicos e regras idênticos; navegação muda e o proprietário mantém acesso |
| T02 | Navegar por teclado e abrir detalhe no computador/tela pequena | Foco visível, menus acessíveis e retorno ao mesmo filtro/página; sem alargamento global da página |
| T03 | Turma de 2026 existente; criar turma de 2027 | Novo ID/contexto; nenhum dado de 2026 é renomeado ou transferido automaticamente |
| T04 | Física I cadastrada; oferecer em duas turmas | Ofertas independentes com cargas e resultados separados; impedir duplicação equivalente na mesma turma |
| T05 | Professor com dois vínculos; substituir em um | Apenas a oferta escolhida recebe novo vínculo; autoria anterior permanece |
| T06 | Dois alunos de mesmo nome; matricular e lançar resultado para um | Identificadores distinguem pessoas; nascimento/contato ausente não é inventado |
| T07 | Aluno transferido com notas antigas | Matrícula anterior e notas permanecem; futuras obrigações respeitam vigência/regra definida; sem copiar notas por suposição |
| T08 | Dois encontros/unidades de 50 minutos na mesma data | 2 aulas, 100 minutos e 1 dia no escopo; aula só prevista não entra na carga ministrada |
| T09 | Aula ministrada corrigida/cancelada | Carga atual correta e versão anterior/motivo preservados; duplicidade real detectada |
| T10 | Mesmo conjunto de aulas nas duas áreas | Totais iguais para escopo equivalente; previsão/saldo e unidades identificados |
| T11 | V1=4, V2=7, V3=10, REC=8; depois REC=3 | MP=7; MF=(8+7+10)/3 na primeira situação e 7 na segunda, conforme política; vazio/0/NC/SN distintos |
| T12 | Período com AV/REC pendente; fechar e tentar editar/importar | Exigir regularização/ciência/ata; bloquear escrita depois; reabrir exige motivo e preserva ata |
| T13 | Lista filtrada com mais de uma página; imprimir e exportar | Impressão inclui todos os resultados previstos pelo filtro, identifica busca adicional; exportação usa escopo declarado e não apenas DOM visível |
| T14 | Algoritmo trimestral e outro ano bimestral/semestral | Não alterar 2026; não assumir pesos/meta/final de nova política; casos sem regra ficam para configuração |
| T15 | Migração/backup com notas, SN/NC, justificativas, logos e acompanhamento | Totais e valores preservados, conflitos revisados e retorno/restauração demonstrados |
| T16 | Professor A, professor B e coordenação de duas escolas; consultar IDs diretamente | Recusar leitura/escrita/relatório/exportação fora do escopo no servidor, inclusive acesso por URL/API e após retirada de permissão |

Ampliar T11 com empate na menor nota, REC igual à menor, arredondamento/truncamento, avaliação ausente e média manual importada. Não tratar aprovação como consequência automática do teste numérico.

## Critério geral de pronto

Especificação pertinente atualizada; decisão aberta impeditiva resolvida; percurso implementado sem perder dados; verificações necessárias passam; navegação/responsividade pertinentes conferidas; backup/importação/exportação continuam compatíveis ou migração documentada; resultado registrado com limites reais. Só então marcar a tarefa como concluída.

## Reutilização das verificações atuais

O repositório possui testes do JavaScript do HTML em DOM simulado. Exemplos de grupos a preservar: recuperação/pontos, disciplinas/turmas, comparativos, avaliações, pendências/filtros/agrupamento, fechamento, consulta portátil e layout. Os nomes/caminhos efetivos devem ser conferidos ao iniciar a tarefa; não declarar teste aprovado sem executá-lo.

No diário/cadastros, acrescentar testes de domínio e persistência reais, não apenas comparação de markup. Na fase de servidor, testar transações, concorrência e autorização direta. Este pacote documental foi revisado estruturalmente; não equivale a execução futura de T01–T16.

## Registro de entregas

B01 e B02 foram implementadas em [E1 — Áreas e navegação](../entregas/e1-areas-e-navegacao.md). A entrega registra verificações de alternância/preservação e navegação, incluindo o limite de conferência visual móvel. B03 e B04 foram implementadas em [E2a — Cadastros acadêmicos](../entregas/e2a-cadastros.md). B05–B07 foram implementadas em [E2 — Cadastros acadêmicos e pessoas](../entregas/e2a-cadastros.md). B08–B10 foram implementadas em [E3 — Diário de aulas](../entregas/e3-diario-de-aulas.md). B11–B16 continuam planejadas.
