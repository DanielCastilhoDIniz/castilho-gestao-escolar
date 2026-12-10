# Áreas, fluxos de uso e responsabilidades

A estrutura abaixo é uma especificação de experiência. O acesso atual continua exclusivo do proprietário; uma seleção visual não autentica profissionais.

## Entrada e navegação

P: tela inicial com marca, escola atual e duas escolhas: Coordenação e Professor. Texto curto informa que o proprietário está usando áreas de trabalho. Permitir alternância no cabeçalho, sem duplicar ou limpar dados. Na consulta portátil, manter a indicação de somente consulta e impedir ações de lançamento.

| Área | Menu proposto | Início |
|---|---|---|
| Coordenação | Início, Turmas, Cadastros, Diários, Notas, Pendências, Relatórios, Gestão, Regras | Turmas, pendências prioritárias e situação dos períodos |
| Professor | Início, Minhas turmas, Diário, Notas, Acompanhamento, Relatórios | Ofertas atribuídas, próximo lançamento e registros por conferir |

Não mostrar todos os formulários no início. Cadastros se divide em Escola/ano, Turmas, Disciplinas/ofertas, Professores/vínculos e Alunos/matrículas/responsáveis. Cada listagem oferece busca, situação e ações de criar/editar/inativar pertinentes.

Na fase de proprietário, o professor selecionado é contexto de visualização. Se nenhum vínculo existir, apresentar “Nenhuma turma atribuída” e acesso à coordenação para cadastro. Não atribuir todas as disciplinas a Daniel por suposição.

## Estrutura visual por tela

UI-01 — Menu lateral recolhível no computador, com ícone e nome, item atual e foco visível. No celular, painel de navegação com botão de abrir/fechar, foco previsível e retorno à tarefa.
UI-02 — Barra superior compacta: título da página, instituição e área. Eliminar repetição de ações globais no conteúdo.
UI-03 — Uma faixa de contexto para escola/ano/turma/disciplina/período; ocultar seletores irrelevantes à tarefa, não seus dados.
UI-04 — Uma ação principal por seção. Ações secundárias em Mais opções; ações destrutivas ou fechamento com rótulo explícito.
UI-05 — Uma busca principal e filtros adicionais recolhíveis. Filtros ativos e total de resultados visíveis; ao limpar, não trocar escola/ano inadvertidamente.
UI-06 — Tabelas ordenáveis e paginadas com colunas ajustáveis. Detalhes em painel lateral preservam página, ordem, filtros e posição; cabeçalho/nome fixos onde úteis.
UI-07 — Detalhar notas, justificativas e reposições no contexto do aluno; não exigir percorrer vários menus para resolver uma ocorrência.
UI-08 — Rodapé curto: marca e autoria 2026–2029. Fonte, versão e limitações em Sobre e origem dos dados.
UI-09 — Grafite/berinjela, superfícies claras e cobre de destaque como direção proposta. Texto e símbolos distinguem alertas além das cores.
UI-10 — Mostrar área e contexto no relatório, incluindo seleção e base. Ocultar elementos de navegação na impressão.

## Percurso de cadastro da coordenação

1. Selecionar escola e ano; consultar se a turma já existe.
2. Cadastrar turma e seu turno/série, sem renomear a turma antiga para o novo ano.
3. Oferecer disciplinas à turma e informar carga prevista e política acadêmica aplicável.
4. Cadastrar ou selecionar professores e atribuir vínculos com vigência.
5. Cadastrar ou localizar aluno por identificador, conferir homônimos e criar matrícula.
6. Associar responsáveis e indicar informações ausentes sem fabricá-las.
7. Abrir o resumo da turma e conferir alunos, disciplinas, professores e configuração.

Dados mínimos devem ser suficientes para criar uma turma de teste por formulários, sem editar JSON. Valores ausentes dos boletins legados ficam indicados para complementação posterior.

## Percurso do professor — aulas

1. Escolher a oferta de sua turma e disciplina.
2. Conferir data, professor/vínculo e encontro/horário.
3. Informar conteúdo e quantidade/duração das unidades de aula.
4. Salvar rascunho ou confirmar ministrada. Avisos de calendário/vigência pedem conferência.
5. Conferir resumo de aulas e minutos realizados, com saldo previsto.
6. Corrigir/cancelar com motivo quando necessário, mantendo histórico.

Exceções: sem vínculo válido, não atribuir aula a outro docente silenciosamente; data fora do calendário não é ausência automática; duas aulas no mesmo dia não são duplicidade por si só.

## Percurso do professor — notas

1. Escolher turma/disciplina/período e avaliação.
2. Lançar nota ou situação explícita; validar 0–10 e diferença entre vazio, zero, NC e SN.
3. Abrir pendências e regularizar avaliações/REC pertinentes.
4. Registrar fatos de ausência/reposição; autorização e dispensa institucional seguem a decisão da coordenação.
5. Conferir médias e sua procedência, registrar pareceres/intervenções e emitir relatório da seleção.
6. Sinalizar pronto para conferência, quando esse fluxo for implantado. Isso não fecha o período automaticamente.

## Percurso da coordenação — acompanhamento e fechamento

1. Escolher escola/turma/período e abrir pendências agrupadas.
2. Distinguir registro ausente de média indisponível e de obrigação não aplicável.
3. Consultar professor, aluno e origem antes de decidir exceções.
4. Abrir prévia de fechamento; revisar totais por avaliação e justificativas.
5. Regularizar individualmente ou confirmar lote permitido; registrar responsável, motivo e ciência.
6. Guardar ata; período fechado torna-se consulta até reabertura justificada.

O fechamento atual de notas não é fechamento do diário. A carga de aulas continuará sendo conferida separadamente até definir o encerramento do diário.

## Matriz funcional para a fase de usuários

Capacidades propostas; serão testadas no servidor. “Próprio” significa o vínculo institucional/docente autorizado, não apenas uma seleção da interface.

| Capacidade | Proprietário | Coordenação | Professor |
|---|---|---|---|
| Criar escola | Todas as suas escolas | Não por padrão | Não |
| Configurar ano e turmas | Todas | Própria escola | Consultar contexto pertinente |
| Administrar matrículas e responsáveis | Todas | Própria escola | Consultar somente dados necessários/autorizados |
| Atribuir professores a ofertas | Todas | Própria escola | Consultar próprios vínculos |
| Lançar/corrigir aulas | Todas, com histórico | Escola, correção justificada | Próprios vínculos válidos |
| Lançar notas | Todas | Escola/período aberto | Próprios vínculos/período aberto |
| Autorizar/dispensar reposição | Todas | Própria escola | Solicitar/informar fatos |
| Escrever parecer/intervenção | Todas | Escopo institucional autorizado | Escopo pedagógico dos próprios vínculos |
| Fechar/reabrir notas | Todas | Própria escola, justificativa | Conferir e sinalizar |
| Emitir/exportar relatórios | Todas | Própria escola | Escopo dos próprios vínculos |
| Conceder acessos | Proprietário | Delegação ainda aberta | Não |

Direção, coordenação pedagógica e administrativa terão capacidades específicas futuramente. Não conceder a qualquer papel administrativo acesso irrestrito a pareceres sensíveis por conveniência de menu. O nível exato de visibilidade é decisão A.

## Comportamentos em erro e estados vazios

Formulário inválido mantém dados digitados e identifica o campo. Falha ao salvar informa que o registro não foi confirmado. Importação rejeitada preserva a base anterior. Filtro sem resultados mostra o contexto e opção de limpar. Edição concorrente futura oferece comparação e nova confirmação, sem sobrescrever o outro operador silenciosamente. Período fechado indica consulta e caminho de reabertura para a função autorizada.
