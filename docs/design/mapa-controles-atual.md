# Mapa complementar de controles atuais

Estado: inspeção estática inicial em 10/12/2026; não é inventário exaustivo nem validação funcional. Complementa [inventário de controles](inventario-controles.md). Não foram abertos backups nem fixtures protegidos. Os identificadores abaixo localizam funções em `dist/index.html` e podem mudar.

| Grupo / origem | Controles ou funções observados | Efeito ou destino a confirmar |
| --- | --- | --- |
| Entrada / menu | `renderAreaEntry`, `primaryNavigation`, `data-select-area`, `navToggle` | Alternância de área e navegação; não é login. |
| Contexto | `classYearFilter`, `classSelect`, `subjectSelect`, `switchClass`, `switchSubject` | Escolha de ano, turma e disciplina; retenção de filtros e rascunhos precisa ser detalhada. |
| Notas | `renderTable`, `openSettings`, `applyRecoveryRule`, `recalculate` | Tabela, regras e recálculo; identificar pré-condições e campos alterados. |
| Registros / fechamento | `openAssessmentRecord`, `saveAssessmentRecordForm`, `openTermClosure`, `saveClosureForm` | Registro e fechamento; confirmar permissões locais, efeitos e reabertura. |
| Análises / pendências | `renderAnalytics`, `renderComparison`, `renderGeneralPending`, `applyPendingQuick` | Visualização, filtros e ações rápidas; mapear quais ações gravam. |
| Aluno / acompanhamento | `renderStudent`, `openStudentDrawer`, `saveSupport`, `saveInterventionForm` | Consulta, síntese e intervenções; identificar salvamento e cancelamento. |
| Cadastros | `renderCadastros`, `saveCadYear`, `saveCadClass`, `saveCadDiscipline`, `saveCadOffer` | Anos, turmas, disciplinas e ofertas; verificar todos os diálogos e validações. |
| Pessoas / progressão | `renderPeople`, `savePeopleTeacher`, `savePeopleStudent`, `savePeopleTransfer`, `saveProgression` | Cadastro, transferência e progressão; regras e modos de consulta a detalhar. |
| Diário | `renderDiary`, `exportDiaryCSV` | Tela dinâmica e exportação; mapear cada ação e validação. |
| Importação / exportação | `stageBulletinImport`, `applyBulletinImport`, `exportNotes`, `backup`, `restoreFile`, `offline` | Prévia, aplicação e cópias; preservar distinção entre notas e backup completo. |
| Relatórios | `renderReports`, controles `data-print`, `csv`, `csvAll` | Escopo e filtros de cada saída precisam ser conferidos. |

## Lacunas para a próxima iteração

Para cada controle dinâmico, registrar rótulo, ação, tela anterior e destino, dados alterados, condição de ativação, modo somente consulta, teclado e comportamento de erro. Mapear os eventos que ligam os controles às funções; a existência de uma função não demonstra que o caminho completo está acessível. Conferência em navegador com dados fictícios requer planejamento que preserve a origem e os dados existentes.
