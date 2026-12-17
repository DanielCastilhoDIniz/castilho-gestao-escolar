# Inventário inicial de controles

Estado: levantamento estático inicial em 10/12/2026, não exaustivo. Não foram acessados backups nem dados de boletins. Controles dinâmicos e condições de visibilidade precisam de mapeamento adicional.

| Área ou contexto | Controles observados | Referências no HTML |
| --- | --- | --- |
| Entrada e navegação | Escolha de área, menu de coordenação, alternância de área, abrir/recolher/fechar menu | `renderAreaEntry`, `primaryNavigation`, `navToggle`, `mobileNavClose` |
| Contexto acadêmico | Filtros de ano, turma e disciplina; abas da turma e trimestres | `classYearFilter`, `classSelect`, `subjectSelect`, `classWorkspaceTabs`, `data-term` |
| Notas | Busca, filtro, ordenação, tabela, configurações e recálculo | `controls`, `search`, `filter`, `sort`, `settings`, `recalculate`, `renderTable` |
| Análises e comparação | Período, campo de avaliação, filtro de grupo, exportação e impressão | `insightsView`, `compareView`, `renderAnalytics`, `renderComparison` |
| Pendências | Filtros de período, aluno, disciplina e campo; CSV e impressão | `pendingView`, `renderGeneralPending`, `exportGeneralPendingCSV` |
| Aluno e acompanhamento | Seleção e navegação entre alunos, impressão; ações de intervenção | `studentView`, `renderStudent`, `data-intervention-save`, `data-intervention-edit` |
| Cadastros e diário | Áreas geradas dinamicamente para cadastros, pessoas e diário | `cadastrosView`, `diaryView`, `renderCadastros`, `renderPeople`, `renderDiary` |
| Relatórios | Tipo, período, busca, filtros, aluno, impressão e CSV | `reportsView`, `renderReports`, `data-print`, `csv`, `csvAll` |
| Gestão e dados | Identidade, importação, modelos, exportação, backup, restauração e cópias HTML | `manageView`, `openImport`, `backup`, `restoreFile`, `offline` |
| Avaliação e fechamento | Formulários de registro e fechamento, confirmação | `assessmentRecordDialog`, `termClosureDialog`, `acceptConfirm` |

## Próxima conferência

Para cada controle, registrar rótulo exibido, tela de origem, destino, ação, contexto necessário, efeito sobre dados, acessibilidade e comportamento no modo consulta. Conferir caminhos gerados dinamicamente, condições de habilitação, retorno e atalhos entre telas. Verificar no navegador apenas com dados fictícios e autorização apropriada para qualquer ação que altere dados.
