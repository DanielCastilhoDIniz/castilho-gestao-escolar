# Castilho Gestão Escolar — Constituição

Estado: **rascunho para validação de Daniel**, 10/12/2026. Referências: [inventário inicial](design/inventario-controles.md), [mapa complementar](design/mapa-controles-atual.md) e [visão histórica](projeto/01-visao-e-escopo.md). O código foi inspecionado estaticamente; a existência de funções não comprova todos os fluxos.

## 1. Objetivo e contexto

**Revisão de 17/12/2026.** O código anterior serve como fonte de ideias. O [registro da Etapa B](auditoria-documental.md#9-pauta-de-decisões) identifica as decisões aprovadas de escopo e autoridade. O documento permanece em revisão.

Organizar a gestão escolar e acadêmica para apoiar o trabalho de várias pessoas em várias escolas, preservando os registros existentes e avaliando as ideias anteriores à luz das jornadas. Daniel confirmou a intenção multiusuário e multiescola desde o planejamento inicial. A aplicação atual funciona no navegador como modo do proprietário; ela não oferece, pela seleção visual de área, autenticação individual nem autorização segura por escola.

## 2. Glossário

| Termo | Significado neste documento |
| --- | --- |
| Escola | Instituição cujo contexto e dados precisam ser identificados e isolados na futura operação compartilhada. |
| Ano letivo | Contexto temporal acadêmico de uma escola. |
| Período | Divisão do ano letivo. Bimestres, trimestres e semestres são opções aprovadas. A escola escolhe o regime e os pesos no planejamento. |
| Turma | Grupo acadêmico associado a uma escola e ano letivo. |
| Disciplina | Componente curricular que pode ser oferecido a uma turma. |
| Oferta | Associação de uma disciplina a uma turma em seu contexto acadêmico. |
| Professor | Pessoa cadastrada para atuação docente; cadastro não é conta autenticada. |
| Vínculo docente | Associação de professor a oferta, com condições e vigência quando aplicáveis. |
| Aluno | Pessoa acompanhada pela escola; não confundir com sua matrícula. |
| Matrícula institucional | Vínculo escolar efetivado. Reserva e pré-matrícula ainda não geram o número oficial. |
| Número de matrícula | Identifica o vínculo institucional. Permanece nas rematrículas contínuas e trocas de turma. Reingresso após encerramento gera outro número e preserva a pessoa e seu histórico. |
| Enturmação | Associação do aluno a uma turma por período de vigência. A troca de turma não muda o número institucional. O número de chamada pertence à lista da turma. |
| Matrícula funcional | Número do vínculo do funcionário, independente de login, cargo, ID da pessoa e matrícula estudantil. |
| Aula | Registro de atividade ou conteúdo associado a contexto docente e oferta. |
| Avaliação e nota | Avaliação é a atividade ou registro avaliado; nota é um resultado registrado. Regras específicas dependem da política aplicável. |
| Parecer e intervenção | Registros de acompanhamento pedagógico; seus escopos e visibilidade devem ser definidos. |
| Janela de lançamentos | Prazo para editar registros. Seu fim pode deixar pendências a resolver antes do fechamento oficial. |
| Fechamento do período | Confirmação da coordenação após conferência. Aula ministrada sem chamada impede o fechamento. Demais pendências exigem tratamento ou justificativa conforme a regra. |
| Emissão e publicação | Emitir cria uma versão do documento. Publicar libera a consulta ao destinatário. A publicação de notas tem controle próprio. |
| Ausência em avaliação | N/C registra não comparecimento. Ausência em análise, zero atribuído e nota em branco têm significados distintos. NC com zero no aplicativo anterior é uma convenção histórica. |
| AEE e PEI | Atendimento Educacional Especializado é o serviço. Plano Educacional Individualizado registra metas e acompanhamento. AT significa acompanhante terapêutico. |
| Responsável pelo produto | Daniel decide escopo e prioridades do projeto. Este papel não concede permissão de acesso aos registros de uma escola. |
| Operador histórico | Pessoa que opera a cópia local anterior. A expressão “proprietário” nos materiais históricos pode designar esse operador. |
| Mantenedor | Responsável institucional que administra instituições sob sua responsabilidade e designa gestores. A visão consolidada se restringe às unidades autorizadas. |
| Direção | Administra vínculos e permissões da própria escola e define delegações. A consulta de conteúdo restrito depende de atribuição própria. |
| Função e permissão | A função reúne responsabilidades. A permissão autoriza uma ação dentro de um alcance e de uma vigência. Atribuir uma tarefa não libera todo o histórico. |
| Pessoa, vínculo e conta | A pessoa é cadastrada na instituição. O vínculo registra sua relação com a escola. A conta, quando concedida, dá acesso às funções autorizadas naquela instituição. |
| Responsável pelo aluno | Pessoa com vínculo familiar, pedagógico, legal ou financeiro conforme o cadastro. Contato de emergência e autorização de retirada são relações distintas. |
| Coordenação / Professor | Áreas atuais de trabalho e possíveis perfis futuros; a escolha de área atual não autentica uma pessoa. |
| Backup | Cópia destinada à recuperação; sua geração não comprova que foi salva ou restaurada. |

## 3. Perfis e acesso

| Perfil | Situação atual | Intenção futura / limite |
| --- | --- | --- |
| Operador histórico | Opera a aplicação local anterior. | Não existe equivalência automática com um papel do novo produto. |
| Coordenação | Área visual do proprietário; não é conta separada. | Acompanhar e administrar a escola dentro de permissões a definir. |
| Professor | Área visual do proprietário; não é conta separada. | Trabalhar em contexto autorizado; vínculo e permissões não devem ser presumidos. |
| Demais perfis | A aplicação local não comprova autorização individual. | Dez funções de referência e dois perfis opcionais aprovados. A escola configura os vínculos e o alcance. |

## 4. Fluxo principal desejado

A escola configura as atribuições conforme as [funções institucionais](decisoes-pedagogicas.md#funções-institucionais). Os [seis percursos](jornadas/jornadas-iniciais.md#percurso-escolar-em-revisão) ainda aguardam revisão com a escola.

1. O mantenedor designa gestores. A direção configura os acessos institucionais e suas delegações.
2. A coordenação prepara o ano, as ofertas, os critérios e os responsáveis pela chamada. A direção é a referência padrão para a anuência anual.
3. A equipe autorizada mantém os vínculos docentes. A secretaria efetiva matrículas e conduz a enturmação conforme a atribuição da escola.
4. O professor registra as aulas. A chamada cabe ao profissional designado. A ausência de anuência bloqueia notas e permite manter o diário.
5. Professor e coordenação acompanham avaliações e pendências. As permissões de publicação e de emissão de documentos são separadas.
6. A coordenação confere o fechamento. A equipe autorizada pode emitir boletim parcial antes da conclusão. A publicação do parcial exige anuência da coordenação.

CON-D1 registra os limites de autoridade aprovados e a delegação expressa.

## 5. Fora do escopo da fase de documentação

Não fazem parte desta fase a implantação de banco ou backend, autenticação real, sincronização, alteração da interface ou migração de dados. Não significa que estejam excluídos do produto futuro. ⚠️ DECISÃO D2: definir o MVP funcional e o que ficará fora dele, incluindo módulos ainda não especificados.

## 6. Premissas transversais

- Preservar dados existentes, backups e formatos legados; mudanças de modelo exigem plano de migração e recuperação compatível.
- Vazio não é zero; não criar pessoas, vínculos ou decisões acadêmicas por suposição. Políticas e cálculos devem ser identificados e validados por contexto.
- A interface não é mecanismo de autorização. Antes de uso compartilhado, projetar autenticação, autorização e isolamento entre escolas e pessoas. Dados escolares e de menores exigem tratamento apropriado, com requisitos concretos a definir.
- Operação atual por navegador não sincroniza automaticamente entre origens ou dispositivos. ⚠️ DECISÃO D3: fonte de dados, retenção, recuperação e operação futura.
- Não executar testes nem instalar dependências sem solicitação explícita. Critérios de qualidade e evidências serão definidos no documento próprio.

## 7. Decisões em aberto

Nas referências externas a este documento, usar CON-D1 a CON-D5. Os níveis de confirmação abaixo distinguem decisões do produto de escolhas da escola.

| ID | Decisão e opções a avaliar | Impacto se adiada |
| --- | --- | --- |
| D1 | Regra geral aprovada. O mantenedor administra as instituições autorizadas e nomeia gestores. A direção administra sua escola. A substituição exige delegação expressa. | A instituição identifica os titulares, os substitutos e as atribuições delegadas. |
| D2 | Recorte inicial aprovado na Etapa B. Operação interna, do registro de aulas ao boletim, com planejamento anual e entregas por período. | Portais e financeiro ficam para depois. O recorte não autoriza iniciar implementação. |
| D3 | Fonte de dados compartilhada, retenção, backup e recuperação; avaliar opções compatíveis com multiescola. | Impede definir operação, migração e continuidade entre dispositivos. |
| D4 | Requisitos de privacidade, dados de menores, prazo de retenção e exclusão; avaliar necessidades e obrigações aplicáveis. | Impede definir coleta, acesso e ciclo de vida dos dados. |
| D5 | Parcial. Regimes, alternativas de cálculo e regras gerais de fechamento aprovados. Conferir escolhas, valores e exceções da unidade piloto com o PPP e o regimento. | Não aplicar configurações de outra instituição por suposição. |

## 8. Fatias sugeridas

Após validação deste documento e da arquitetura: inventário e contratos de preservação; navegação; definição de acesso e isolamento; cadastro acadêmico e matrícula; diário e avaliações; relatórios e fechamento. A ordem funcional final depende de D1–D5. Nenhuma fatia está aprovada como SPEC apenas por constar aqui.

## 9. Complemento de visão de produto — para revisão

O Castilho é concebido como software web de gestão educacional para instituições brasileiras, com várias pessoas e instituições. O primeiro ciclo deverá atender ao ensino médio da educação básica, iniciando com duas ou três instituições; a evolução pretendida inclui ensino fundamental, cursos técnicos e graduação. A ordem e o momento de cada expansão continuam em aberto.

O produto pretende apoiar aulas, notas, frequência, avaliações, datas, pendências, administração e, em etapa a definir, financeiro. A finalidade é reunir informações e apoiar o trabalho de cada setor. Cada público terá uma interface apropriada à sua jornada: computadores e notebooks são prioritários para gestores; a consulta do aluno deve ser legível e simples também em smartphones e tablets. O recorte inicial segue CON-D2.

### Organização institucional e acesso pretendido

Cada instituição ou unidade tem sua hierarquia e responsáveis. Uma organização com mais de uma unidade poderá precisar de um gestor com acesso explicitamente autorizado a duas ou mais unidades. Isso é uma necessidade a contemplar, não acesso automático a toda a organização. A relação exata entre organização, instituição, campus e unidade permanece a definir.

| Papel de referência | Direção informada pelo proprietário; limites exatos ainda em aberto |
| --- | --- |
| Aluno | Inicialmente consulta suas informações autorizadas pela web; solicitações, dúvidas e contestações são possibilidade futura. |
| Professor | Acesso às disciplinas e turmas em que leciona; atividades como aulas, avaliações, frequência, notas, tarefas e ocorrências dentro do escopo autorizado. |
| Coordenação pedagógica | Acompanhamento pedagógico abrangente e cadastros pedagógicos; permissões concretas, inclusive alteração de notas, dependem da configuração autorizada. |
| Administrativo | Operações administrativas conforme atribuição, sem presumir acesso a informações pedagógicas. |
| Direção / gestão | Acompanhamento e administração conforme atribuição; a instituição deverá poder configurar liberações e permissões. Alterar notas depende de permissão definida. |
| Gestor de múltiplas unidades | Possibilidade de acesso às unidades explicitamente autorizadas, quando necessário e conforme o desenho de delegação. |

As capacidades aprovadas estão nas [funções institucionais](decisoes-pedagogicas.md#funções-institucionais) e nas matrizes de portaria e de encaminhamentos. A escola registra as unidades autorizadas e as delegações conforme CON-D1. A autorização para uma ação administrativa não dá acesso geral a conteúdo restrito.

### Configurações acadêmicas e glossário

A direção desejada inclui regras configuráveis para organização de períodos (bimestrais, trimestrais ou semestrais), calendário e cargas horárias por contexto. A disponibilidade, o significado e a validade institucional de cada configuração devem ser pesquisados e definidos para cada caso; a lista não é uma declaração de conformidade normativa. As regras históricas devem continuar preservadas.

A periodicidade mensal citada no histórico continua como hipótese. Termos para aprofundar na validação institucional incluem **organização mantenedora**, **instituição**, **campus**, **unidade escolar**, **etapa**, **modalidade**, **calendário letivo**, **carga horária**, **frequência**, **atividade**, **ocorrência** e **permissão**. Não tratar termos como equivalentes nem fixar definições legais antes de consultar fontes apropriadas e confirmar o uso no produto.

### Primeira entrega aprovada

**Recorte aprovado em 17/12/2026 (CON-D2).** O produto contempla ensino fundamental e médio. A validação começa pelo ensino médio. O planejamento cobre o ano inteiro, com entregas por período.

A equipe interna começa com a estrutura escolar e os acessos necessários para registrar aulas, frequência e notas, calcular médias e emitir boletins. O boletim é o primeiro documento. Outros documentos, os portais do aluno e dos responsáveis e o financeiro ficam para entregas posteriores. O [plano](planos/plano-inicial.md#prioridades-de-entrega) separa o recorte aprovado das demais propostas.

A aprovação de escopo mantém a revisão documental das jornadas antes da escolha e justificativa da tecnologia e da arquitetura. CON-D5 continua sujeita aos parâmetros da instituição.
