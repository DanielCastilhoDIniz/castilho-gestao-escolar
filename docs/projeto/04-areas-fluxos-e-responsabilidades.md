# Áreas, fluxos de uso e responsabilidades

O percurso e a matriz de três perfis retratam o planejamento anterior. Para o novo produto, consultar as [responsabilidades por função](../decisoes-pedagogicas.md#funções-institucionais), os trechos datados e a seção Demandas por perfil. Selecionar uma área na cópia local não autentica profissionais.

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

**Histórico v0.2.** A coluna Proprietário descreve uma hipótese anterior. Não atribuir seus poderes ao mantenedor, à direção ou ao responsável pelo produto. Ver [glossário e limites de autoridade](../constitution.md#2-glossário).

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
| Administração de acessos | Proprietário ou mantenedor designa os gestores das instituições sob sua responsabilidade | Somente por delegação da direção, dentro do alcance autorizado | Pode solicitar ampliação mediante autorização superior |

**Direção e delegações (16/12/2026).** A direção administra funcionários e permissões da própria escola. A instituição configura as delegações e mantém o histórico das concessões e revogações. A [hierarquia inicial de acessos](../decisoes-pedagogicas.md#hierarquia-de-acesso-por-função-e-setor) orienta o detalhamento das permissões por cargo e ação.

A distribuição de trabalho aprovada consta abaixo. O alcance entre unidades e as exceções de acesso permanecem em CON-D1. O sigilo continua obrigatório para tarefas delegadas.

### Demandas por perfil

A estrutura de [funções institucionais](../decisoes-pedagogicas.md#funções-institucionais) foi aprovada em 16/12/2026. A [matriz da portaria](../decisoes-pedagogicas.md#permissões-operacionais-da-portaria) define as permissões de circulação aprovadas. Os dez perfis, suas responsabilidades padrão e as [permissões para encaminhamentos](../decisoes-pedagogicas.md#permissões-para-encaminhamento-de-demandas) estão aprovados. O [quadro de funcionários](../decisoes-pedagogicas.md#quadro-de-funcionários-e-controle-de-circulação) inclui também as equipes de apoio, independentemente de login ou atribuições detalhadas. A aprovação de um perfil não concede por si só poderes para editar notas, administrar acessos ou consultar documentos restritos.

| Perfil | O que pode consultar e assumir | Quando transferir ou pedir apoio | Limite de atuação |
| --- | --- | --- | --- |
| Direção | Demandas institucionais da escola que exijam decisão superior. | Delegar a execução e acompanhar o resultado. | Decidir dentro da própria alçada e preservar o sigilo de registros individuais. |
| Vice-direção | Pendências de horário, circulação e funcionamento dos turnos atribuídos. | Encaminhar decisões institucionais à direção e assuntos de ensino à coordenação. | Representar a direção somente nas atribuições delegadas. |
| Coordenação administrativa | Recursos, infraestrutura, organização operacional e demandas administrativas. | Encaminhar à direção decisões que excedam sua alçada. | Atuar dentro das permissões administrativas concedidas. |
| Coordenação pedagógica | Planejamento, avaliações, notas, rendimento, intervenções e acompanhamento docente nas turmas autorizadas. | Solicitar apoio da orientação quando a adaptação ou convivência repercutir na aprendizagem. | Respeitar as regras específicas de notas, fechamento e acesso a pareceres. |
| Orientação educacional | Atendimentos, convivência, adaptação e contatos familiares dos casos autorizados. | Acionar a coordenação para ações de aprendizagem e a direção para decisões institucionais. | Compartilhar orientações pertinentes sem abrir relatos restritos ou laudos. |
| Coordenação disciplinar | Ocorrências e encaminhamentos disciplinares no âmbito autorizado. | Articular a mediação com a orientação e submeter à direção as decisões que excedam sua alçada. | Aplicar o regimento conforme as atribuições da escola, sem sanção automática. |
| Psicopedagogia | Dificuldades de aprendizagem, adaptações e intervenções especializadas nos casos autorizados. | Articular estratégias de aprendizagem com a coordenação pedagógica e os professores envolvidos. | Compartilhar apenas as orientações pertinentes, preservando documentos e pareceres restritos. |
| Secretaria | Matrículas, documentação, solicitações e registros administrativos, agendamentos e chamadas quando autorizadas. | Encaminhar decisões pedagógicas à equipe habilitada. | Agendar um atendimento sem consultar o teor de pareceres restritos. |
| Auxiliar de secretaria | Atividades administrativas expressamente delegadas. | Consultar o responsável pela delegação em caso de dúvida. | Respeitar o alcance da delegação. |
| Professor | Planejamento, diário, frequência, avaliações, tarefas e acompanhamento das próprias turmas e disciplinas. | Solicitar apoio e informar o resultado da ação atribuída. | Concluir sua ação não encerra os demais encaminhamentos do caso. |

**[Plano Educacional Individualizado](../decisoes-pedagogicas.md#plano-educacional-individualizado-pei).** A escola identifica os responsáveis pela elaboração e pelo acompanhamento. Os professores participam da elaboração e das atualizações. A equipe registra a participação e a ciência da família. O acesso respeita função, vínculo e sigilo.

**[Profissionais externos](../decisoes-pedagogicas.md#profissionais-externos-e-serviços-especializados).** A escola pode recomendar uma especialidade e acompanhar [encaminhamentos e devolutivas](../decisoes-pedagogicas.md#encaminhamentos-externos-e-devolutivas) mesmo sem conceder login externo. A família escolhe o profissional. A equipe registra as intervenções e justifica a conclusão, inclusive sem resposta. Quando autorizado, o profissional atua durante o período concedido, apenas nos alunos ou casos e nas ações permitidas. O fim do acesso preserva a autoria e a guarda institucional conforme a política de retenção.

**Perfis opcionais.** A escola pode habilitar [segurança escolar e enfermaria](../decisoes-pedagogicas.md#segurança-escolar-enfermaria-e-emergências) separadamente. A segurança registra incidentes e providências. A enfermaria registra atendimentos e encaminhamentos e restringe os dados de saúde aos profissionais de saúde autorizados. A direção pode designar quem confere a entrega e a atualização cadastral, inclusive [sem enfermaria própria](../decisoes-pedagogicas.md#escolas-sem-enfermaria-própria). A atribuição exclui avaliação clínica e acesso automático aos documentos. A coordenação pode encaminhar orientações previamente fornecidas. Professores e cantina podem receber orientações específicas sem acesso à [ficha de saúde](../decisoes-pedagogicas.md#cadastro-restrito-de-saúde-do-aluno) ou aos documentos clínicos. A emergência pode envolver qualquer pessoa presente na instituição.

**Regras por ação.** A [distribuição interna](../decisoes-pedagogicas.md#distribuição-de-demandas-dentro-de-um-setor) permite assumir uma demanda da caixa compartilhada ou receber atribuição do gestor ou automática. O responsável pode solicitar transferência. Quando houver confirmação, o destino autorizado aceita ou devolve com justificativa. O responsável registra a providência e o responsável ou gestor competente documenta a resolução. A [matriz aprovada](../decisoes-pedagogicas.md#permissões-para-encaminhamento-de-demandas) orienta a validação local por unidade, turno, turma ou caso. A [fila do setor](../architecture.md#modularidade-e-consultas-por-setor) exibe resumos autorizados. A última pendência resolvida ou cancelada encerra o atendimento.

Quem acumula cargos usa uma [conta por instituição](../decisoes-pedagogicas.md#conta-por-instituição-e-múltiplas-funções). Cada instituição administra exclusivamente seus vínculos e permissões. O histórico identifica o profissional e a função exercida em cada ação, respeitando os limites de autoridade dessa função. A passagem de uma demanda a outro setor não libera acesso integral ao histórico. Uma solicitação urgente segue o protocolo da instituição.

## Comportamentos em erro e estados vazios

Formulário inválido mantém dados digitados e identifica o campo. Falha ao salvar informa que o registro não foi confirmado. Importação rejeitada preserva a base anterior. Filtro sem resultados mostra o contexto e opção de limpar. Edição concorrente futura oferece comparação e nova confirmação, sem sobrescrever o outro operador silenciosamente. Período fechado indica consulta e caminho de reabertura para a função autorizada.
