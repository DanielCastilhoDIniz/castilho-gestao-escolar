# E2a — Anos, turmas, disciplinas e ofertas

Estado: B03 e B04 implementadas em 10/12/2026. B03–B07 implementadas (E2). Diário de aulas permanece para E3.

## Percurso entregue

Coordenação → Cadastros reúne quatro abas, filtros de escola/ano/situação e busca, tabelas ordenáveis e histórico local das alterações. O proprietário continua com acesso integral. Não foram criadas contas nem permissões de profissionais.

- Ano letivo: ano, escola existente, datas opcionais de início/fim e situação.
- Turma: ano, nome, etapa, turno e situação. Criar turma não cria alunos ou resultados.
- Disciplina: catálogo por escola com nome, código opcional e situação; renomear preserva a identidade das ofertas e das notas.
- Oferta: disciplina vinculada à turma, carga prevista em aulas e duração em minutos opcionais, situação. Uma disciplina pode ter ofertas independentes em várias turmas. Duplicidade da mesma disciplina na turma é recusada, inclusive se inativa.

Campos que não constavam dos boletins permanecem sem informação. Os quatro contextos de 2026 são derivados dos dados existentes, preservando seus identificadores, estudantes, notas, regras, pareceres e fechamentos. Nenhuma turma de demonstração faz parte da publicação.

## Integração e persistência

A coleção escolar recebe `registry.version=1`, com anos, turmas, disciplinas, ofertas e histórico de até 500 operações. Backups antigos sem esse campo continuam aceitos; a estrutura é derivada dos catálogos. Validação verifica datas, limites, unicidade, referências e isolamento de escola. Cada edição é validada antes de persistir, com restauração do estado anterior se falhar. A conciliação de uma cópia inicial com dados locais considera também a atualização dos cadastros.

Turma sem oferta permanece no cadastro e é indicada no panorama; a primeira oferta cria seu contexto acadêmico vazio, com períodos planejados, sem alunos, notas ou pendências artificiais. A matrícula de alunos ficará para B06. Disciplina adicionada a turma com alunos recebe campos vazios, preservando os resultados anteriores. Não se adiciona disciplina a boletim com período formalmente fechado antes de reabri-lo. Alterar o ano de turma com alunos é impedido.

A prévia de importação permite selecionar uma turma cadastrada da mesma escola/ano. Nome equivalente com identificador diferente exige escolha explícita; não há junção silenciosa. A importação preserva o vínculo e a carga da oferta. Uma prévia fica inválida quando os cadastros mudam.

JSON completo e HTML portátil incluem a estrutura. Exportações apenas de notas continuam com seu escopo próprio. Na cópia somente consulta, cadastros podem ser lidos; formulários e serviços de alteração permanecem bloqueados. Persistência continua local: não há sincronização entre computadores ou auditoria autenticada no servidor.

## Verificação

`tests/registrations.cjs`: criação/edição, duplicidade, datas, carga, referências, rollback, migração legada, turma vazia, preservação das notas, backup/reabertura e conciliação com cópia inicial anterior.

`tests/registrations-import.cjs`: destino explícito, união com contexto cadastrado sem duplicação, retenção de oferta/carga, campos de parecer vazios e recusa de prévia desatualizada.

Regressões aprovadas: recuperação, turmas, disciplinas, atualização dos boletins de dezembro, áreas, interface da coordenação, identidade escolar, consulta portátil, médias derivadas, fechamento, classificação trimestral, avaliações, filtros de pendências e layout. Os testes de identidade e áreas foram ajustados ao novo contexto de cadastros; consulta portátil ganhou verificações dos novos serviços.

Conferência visual na prévia desktop: criação de ano, turma, disciplina e oferta com 80 aulas/50 minutos; acesso ao acompanhamento com zero alunos e retorno aos cadastros. Dados usados nessa conferência permanecem somente na prévia local. Não houve conferência visual em aparelho móvel nesta entrega.

## Pessoas, vínculos e matrículas (E2b)

Professores são cadastrados por escola com nome, e-mail/telefone opcionais e situação. O formulário pode atribuir uma oferta já existente, com início/fim opcionais; outros vínculos são adicionados em novos registros. Inativar o professor preserva seu histórico e encerra as atribuições ativas.

Os estudantes de boletins são materializados como cadastros e matrículas legadas com identificadores estáveis por turma, sem tentar deduzir que nomes iguais em turmas diferentes correspondem à mesma pessoa. Responsáveis permanecem vazios quando não constavam dos boletins. O formulário permite cadastrar aluno, data de nascimento, responsável e telefone, e matricular em turma com disciplinas. Para cada nova matrícula, cria os registros de avaliação vazios na turma, preservando os já existentes. Cadastros podem ser inativados sem apagar histórico. Exportações completas e backups carregam essas informações junto da coleção escolar. A inativação do estudante exige motivo, encerra matrículas ativas com a data atual e preserva notas. Transferência exige data efetiva e motivo, encerra a matrícula de origem e cria uma matrícula ativa na turma de destino com novos campos de avaliação vazios; registros e resultados anteriores permanecem no vínculo antigo. A tabela de alunos mostra as matrículas ativas e encerradas com datas e justificativas. O seletor global de turma é separado por ano letivo. A migração de ano é individual e manual: para cada matrícula da turma de origem, a coordenação escolhe a turma do ano seguinte e registra aprovado, reprovado ou aprovado com dependência, data e justificativa. Dependências exigem disciplinas presentes na oferta de destino. O sistema não infere aprovação por nota; aprovar, reprovar ou depender e selecionar a série de destino são decisões manuais. A matrícula e os registros anteriores permanecem; a nova matrícula recebe notas vazias. As decisões e disciplinas de dependência ficam no histórico de progressão.

A alteração do nome de estudante legado é refletida nos catálogos vinculados mantendo seus IDs de notas. Campos pessoais ausentes continuam opcionais. Esta é uma aplicação local por navegador, sem sincronização multiusuário ou autenticação individual; não compartilhar dados pessoais em HTML público.

## Próximo percurso

E3: diário de aulas associado às ofertas e docentes, com carga prevista e ministrada. Calendário, bimestres/semestres e autenticação por profissional permanecem em etapas posteriores; esta entrega usa o modelo trimestral existente. Calendário, bimestres/semestres e autenticação por profissional permanecem em etapas posteriores; esta entrega usa o modelo trimestral existente.
