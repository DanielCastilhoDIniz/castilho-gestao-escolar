# Castilho Gestão Escolar — decisões pedagógicas

Registro de 11/12/2026, consolidado a partir do trecho recuperado da conversa anterior e das decisões tomadas na retomada. Descreve o funcionamento desejado para a especificação do produto. O que já existe na aplicação deve ser confirmado no código.

**Ponto de retomada (17/12/2026).** [Etapa B aprovada](auditoria-documental.md#9-pauta-de-decisões). O ensino fundamental e o médio integram o produto. Validar primeiro o ensino médio, com operação interna e entregas por período dentro do planejamento anual. A prioridade é registrar aulas, frequência e notas, calcular médias e emitir boletins. Outros documentos, portais e financeiro vêm depois. A revisão documental de J01 a J06 está registrada. Retomar a [validação com a escola](jornadas/jornadas-iniciais.md#pontos-para-validação-com-a-escola) antes de discutir a stack e a arquitetura.

[Responsabilidades](#matriz-institucional-de-responsabilidades) · [Avaliações](#calendário-de-provas-e-pendências) · [Matrículas](#matrícula-e-documentação-escolar) · [Boletins](#emissão-e-atualização-dos-boletins) · [Diário](#aulas-previstas-e-regularização-da-chamada) · [Lacunas](#decisões-do-núcleo) · [Resumo anterior](#histórico-de-retomada)

## 1. Quem configura, quem aprova e quando

Na configuração pedagógica, a escola define separadamente os parâmetros de publicação da **agenda escolar** e das **notas**. A coordenação habilitada pode selecionar as opções disponíveis e preencher ou editar os valores de cada configuração.

- No cadastro de pessoas e funcionários, a direção atribui permissões por função ou setor. A gestão pode solicitar ampliações ou reduções individuais conforme a hierarquia escolar. A escola pode ter coordenações pedagógica, administrativa e disciplinar/psicopedagógica. A pedagógica organiza o calendário por padrão. O documento de atribuições da escola deverá orientar o detalhamento desses perfis.
- No período de planejamento, previamente definido, o coordenador habilitado configura o perfil pedagógico em conjunto com a direção. Todos os parâmetros da configuração pedagógica da escola são editáveis pela coordenação habilitada, inclusive os que já vêm preenchidos por padrão. As alterações seguem as regras de autorização e histórico do planejamento. A intenção é oferecer modelos de funcionamento que a escola possa ajustar. A composição desses modelos fica para etapa posterior.
- A escola pode copiar todas as regras de um ano para o seguinte e editá-las durante o planejamento. **A anuência é sempre anual**, mesmo quando nenhuma regra muda. A coordenação valida o conjunto e o responsável pela anuência confirma a versão pelo próprio acesso. O registro identifica pessoa, função, data, ano letivo e versão.
- O objetivo é concluir antes do início das aulas. Se o planejamento avançar pelo período letivo, a recomendação é fechá-lo até a primeira avaliação. **O lançamento de notas depende da anuência.** Chegar à primeira avaliação sem confirmação exige alerta crítico para coordenação e direção. O professor pode preparar aulas, registrar conteúdo ministrado e fazer a chamada enquanto aguarda.
- As configurações formam um anexo do Projeto Político-Pedagógico (PPP). A escola poderá anexar seu PPP e imprimir um resumo das regras, calendário, dias letivos e alcance das decisões, com ano, versão, data e espaço para assinaturas da coordenação e da direção.
- O primeiro perfil considerado é o de escola privada de ensino fundamental e médio da Paraíba, com a direção como responsável padrão. Para outras instituições e estados, a função autorizada depende das normas aplicáveis e do regimento. A LDB atribui à escola a elaboração e execução da proposta pedagógica, com participação docente. A obrigatoriedade da anuência anual aqui descrita é uma decisão do produto. A competência formal na primeira instituição ainda precisa ser conferida em seu regimento. [LDB, arts. 12, 13 e 17](https://www.planalto.gov.br/ccivil_03/leis/l9394compilado.htm) · [CEE-PB — autorização de funcionamento](https://cee.pb.gov.br/noticias/como-uma-escola-e-autorizada-a-funcionar-entenda-o/)

### Matriz institucional de responsabilidades

A [ficha de organização da equipe no guia](guia-apoio-pedagogico.md#6-organização-da-equipe-escolar) complementa o planejamento. A escola ainda precisa validar seu organograma, as funções acumuladas, as substituições e as alçadas conforme o [cruzamento com o PPP](ppp-cruzamento-e-horarios.md).

A matriz de responsabilidades integra a configuração institucional de todo o Castilho, incluindo as áreas pedagógica, administrativa, financeira e de secretaria. Durante o planejamento, a escola personaliza os papéis por tipo de demanda. Pode reaproveitar e ajustar a matriz nos anos seguintes, com a anuência anual prevista nesta seção.

| Papel | Atribuição | Padrão |
| --- | --- | --- |
| Responsável principal | Profissional ou setor que conduz a demanda e garante seu acompanhamento até a conclusão. | Obrigatório |
| Apoio | Colabora com a execução. | Opcional |
| Consultado | Contribui antes da decisão. Sua consulta não exige aprovação. | Opcional |
| Informado | Recebe a comunicação do resultado conforme seu acesso. | Opcional |

A atribuição de um papel respeita as permissões por ação, as alçadas de decisão e o sigilo. Por si só, não concede acesso ao relato integral, poder de decisão ou permissão de edição.

#### Central de trabalho por setor

Cada setor dispõe de um painel inicial próprio. A instituição escolhe os módulos que habilita. Cada profissional vê os módulos e as demandas que correspondem às suas permissões na instituição e na função ativa.

- **Minhas demandas e demandas da equipe.** O painel distingue o trabalho atribuído ao profissional das demandas do setor que ele pode consultar. As duas visões usam o mesmo registro e respeitam a modalidade de distribuição escolhida pela escola.
- **Resumo e personalização.** Os indicadores resumem pendências, atrasos e prioridades. O profissional pode reorganizar os componentes do painel. Os alertas críticos ativos permanecem visíveis aos responsáveis.
- **Pesquisa e filtros.** A pesquisa se limita ao setor e ao alcance autorizado. A lista permite filtrar por responsável, período, situação e assunto. O sistema carrega os detalhes somente quando o profissional os solicita e tem permissão para consultá-los.
- **Visão da gestão.** Gestores autorizados podem consolidar os indicadores dos setores sob sua responsabilidade. A consulta de um total preserva as restrições de acesso aos casos individuais.

A central segue a [diretriz de modularidade e consultas por setor](architecture.md#modularidade-e-consultas-por-setor). A composição visual, a estratégia de consulta e os critérios de desempenho serão detalhados na especificação e na revisão de arquitetura da fatia.

#### Distribuição de demandas dentro de um setor

A escola pode configurar como distribuir as demandas recebidas pelo setor, respeitando as permissões e o sigilo da matriz institucional.

- **Caixa compartilhada (padrão).** Os funcionários autorizados visualizam a demanda e um deles assume a responsabilidade.
- **Distribuição pelo gestor.** O gestor do setor atribui a demanda a um funcionário.
- **Distribuição automática.** O sistema encaminha a demanda a um funcionário conforme as regras configuradas pela escola.

Em qualquer modalidade, enquanto nenhum funcionário assumir a demanda, o setor continua responsável por ela. A pendência permanece visível no painel do setor, sob acompanhamento do gestor.

#### Transferência entre setores

Por padrão, o setor de origem continua responsável até que o destino confirme o recebimento. O destino pode aceitar ou devolver a demanda. Para devolver, deve registrar uma justificativa. Na devolução, a responsabilidade permanece na origem. A escola pode habilitar a transferência automática, em que o destino assume a responsabilidade no momento do encaminhamento, sem confirmação manual.

O recebimento pelo setor é distinto da atribuição individual. Depois do recebimento, a demanda segue a modalidade de distribuição interna do destino. O histórico da mesma demanda registra origem, destino, responsáveis, datas e motivos dos repasses e devoluções.

A escola pode definir um prazo para confirmar o recebimento. Se o prazo vencer sem confirmação, o sistema alerta o gestor. Esse prazo é independente do prazo opcional de resolução. Uma demanda urgente segue o protocolo institucional sem esperar pelo registro.

**Para avaliar depois.** Sugestão de destino conforme origem, canal e assunto, identificação de atrasos e repasses repetidos.

#### Permissões para encaminhamento de demandas

A instituição pode ajustar as permissões abaixo por função e setor. Cada operação respeita o vínculo, a alçada, o alcance autorizado e as regras de sigilo. O histórico registra quem realizou a ação, em qual função, quando e o que mudou.

| Ação | Responsável autorizado por padrão |
| --- | --- |
| Criar demanda | Profissional autorizado. |
| Assumir demanda disponível na caixa compartilhada | Integrante autorizado do setor. |
| Atribuir demanda a outro funcionário | Gestor do setor. |
| Solicitar transferência | Responsável atual pela demanda. |
| Aceitar ou devolver transferência com confirmação | Profissional autorizado pelo setor de destino. A devolução exige justificativa. |
| Alterar prioridade | Responsável ou gestor do setor. |
| Alterar prazo | Gestor ou profissional autorizado. |
| Registrar providências | Responsável pela execução. |
| Encerrar demanda | Responsável ou gestor competente, com registro da resolução. |
| Cancelar ou reabrir demanda | Gestor competente, mediante justificativa. |
| Consultar demandas de outros setores | Gestão, conforme autorização e confidencialidade. |
| Consultar indicadores gerais | Direção e gestores autorizados. |

A matriz preserva a distribuição automática e a transferência sem confirmação quando configuradas. A resolução de uma demanda encerra o atendimento vinculado somente se for a última pendência. O cancelamento e a reabertura respeitam as alçadas específicas de cada fluxo.

Cada setor opera sua fila de forma independente. A [arquitetura modular](architecture.md#modularidade-e-consultas-por-setor) orienta como consultar resumos, compartilhar encaminhamentos e abrir detalhes autorizados.

#### Hierarquia de acesso por função e setor

A instituição pode configurar delegações. O padrão inicial do Castilho distribui a administração de acessos da seguinte forma.

| Perfil | Atribuição padrão |
| --- | --- |
| Mantenedor (proprietário institucional) | Administra as instituições sob sua responsabilidade, designa os gestores e consulta a visão consolidada somente das unidades autorizadas. |
| Direção | Administra a própria escola, seus funcionários e permissões. Pode delegar atribuições à coordenação. A substituição da direção exige delegação expressa, limitada às atribuições concedidas. |
| Coordenação | Administra somente as permissões que a direção lhe delegou, dentro do alcance autorizado. |
| Demais funcionários | Podem solicitar ampliação de acesso, sujeita à autorização superior. |

O sistema mantém o histórico de todas as concessões e revogações de acesso, inclusive das delegações. A hierarquia define quem administra os acessos. As permissões específicas sobre informações e ações dependem do vínculo, da função e das regras de sigilo.

#### Funções institucionais

A escola pode criar funções e habilitar, desabilitar ou renomear as funções padrão. Um profissional pode acumular várias funções. Por exemplo, uma única pessoa pode responder pela coordenação pedagógica, pela orientação educacional e pela coordenação disciplinar.

| Função padrão | Responsabilidade predominante |
| --- | --- |
| Direção | Administração institucional, permissões, aprovações e decisões superiores. |
| Vice-direção | Funcionamento dos turnos, circulação e pendências operacionais. Representa a direção nos limites da delegação. |
| Coordenação pedagógica | Planejamento, avaliações, notas, rendimento, intervenções e acompanhamento docente. |
| Coordenação administrativa | Recursos, infraestrutura, organização operacional e demandas administrativas. |
| Orientação educacional | Convivência, adaptação, escuta e acompanhamento das famílias. |
| Coordenação disciplinar | Disciplina, ocorrências, aplicação do regimento escolar e encaminhamentos. |
| Psicopedagogia | Dificuldades de aprendizagem, adaptações e intervenções especializadas. |
| Secretaria | Matrículas, documentação, registros administrativos, agendamentos e chamadas quando autorizadas. |
| Professor | Planejamento, diário, frequência, avaliações, tarefas e acompanhamento das turmas sob sua responsabilidade. |
| Auxiliar de secretaria | Atividades administrativas expressamente delegadas. |

As permissões acompanham as funções exercidas dentro dos limites autorizados pela direção. Acumular funções preserva as restrições de sigilo e a autoridade exigida para cada ação. A [matriz de demandas por perfil](projeto/04-areas-fluxos-e-responsabilidades.md#demandas-por-perfil) registra as responsabilidades padrão aprovadas. A instituição valida o alcance local de cada ação. Os padrões de [encaminhamento](#permissões-para-encaminhamento-de-demandas) e [portaria](#permissões-operacionais-da-portaria) já foram aprovados. Cada encaminhamento continua com um responsável principal.

##### Conta por instituição e múltiplas funções

Cada funcionário autorizado a acessar o sistema utiliza uma única conta dentro de cada instituição, independentemente da quantidade de funções exercidas nela. Pode personalizar a área inicial, consultar suas pendências em um painel consolidado e alternar entre as áreas das funções autorizadas. Por exemplo, quem leciona e coordena pode acompanhar as pendências de ambas as funções e abrir a área correspondente a cada atividade.

O sistema exibe os módulos conforme as permissões do profissional e registra no histórico a pessoa e a função em que realizou cada ação. A reunião das pendências no painel preserva os limites de autoridade, o sigilo e o alcance dos vínculos institucionais. Cada instituição administra exclusivamente suas contas, vínculos e permissões. Um professor que trabalha nas escolas A e B tem dois logins distintos e deve se autenticar separadamente em cada escola. O painel reúne apenas as pendências da instituição acessada. A alteração ou revogação do acesso em A não afeta o acesso em B.

O sistema identifica automaticamente a função pela atividade. Por exemplo, quem acumula docência e coordenação atua como professor ao registrar suas aulas e como coordenador ao autorizar uma reposição. Quando mais de uma função permite a ação, vale a função da área em que o profissional está navegando. A função ativa permanece visível e pode ser alterada manualmente entre as funções autorizadas da mesma instituição, sem novo login.

##### Compartilhamento de informações entre equipes

A direção define as permissões padrão de cada função, respeitando os limites de confidencialidade. O acompanhamento profissional do professor e o acompanhamento pedagógico individual do aluno mantêm registros separados.

- **Encaminhamento entre setores.** Cada profissional recebe apenas as informações necessárias à sua atribuição. A equipe pode encaminhar a demanda sem liberar o histórico de origem. Por exemplo, a equipe psicopedagógica pode orientar o professor sobre uma adaptação de prova sem compartilhar laudos ou relatos confidenciais.
- **Acesso complementar.** O profissional pode solicitar informações adicionais. A liberação depende de autorização de quem tem competência sobre o registro. O acesso pode valer por período determinado, inclusive em substituições.
- **Revogação.** Ao terminar o vínculo, a função ou a autorização temporária, o sistema retira os acessos decorrentes dessa concessão. Preserva as permissões sustentadas por outras funções ou vínculos ativos, a separação entre instituições e a autoria dos registros.
- **Rastreabilidade.** O histórico registra consultas e compartilhamentos de informações restritas, além das concessões e revogações de acesso, identificando a pessoa, a função exercida e a data e hora da ação.

##### Quadro de funcionários e controle de circulação

A escola registra no quadro de funcionários todas as pessoas que integram sua equipe, inclusive porteiros, inspetores escolares e de corredor, profissionais de higienização, limpeza e manutenção geral e demais equipes de apoio. Os dez perfis padrão e os [perfis opcionais de segurança escolar e enfermaria](#segurança-escolar-enfermaria-e-emergências) são referências para a distribuição do trabalho. A escola pode cadastrar outros cargos sem precisar detalhar atribuições, distribuir tarefas ou criar uma conta de acesso.

Cada funcionário tem vínculo e [matrícula funcional](#matrícula-funcional), mesmo sem login. A escola mantém o histórico do vínculo. A inclusão no quadro, por si só, não concede permissões no sistema.

##### Cadastro geral de pessoas e portaria

A instituição mantém um cadastro centralizado de quem frequenta a escola. Uma pessoa pode ter diferentes vínculos na mesma instituição. A escola escolhe os controles operacionais que utilizará e os profissionais autorizados a administrá-los.

- **Terceirizados.** O cadastro identifica o profissional, a empresa contratada, a atividade e o período de prestação do serviço.
- **Prestadores eventuais.** A escola registra os profissionais que realizam serviços pontuais e o serviço prestado.
- **Visitantes.** A equipe registra a identificação do visitante, o motivo da visita e a pessoa ou o setor procurado.
- **Entradas e saídas.** A portaria registra a data e o horário de cada entrada e saída. Quando a entrada exige autorização, o registro identifica o funcionário que a concedeu.
- **Crachá funcional.** A escola pode emitir crachás com fotografia, nome, função e matrícula funcional.
- **Acesso físico pelo crachá.** O [controle de acesso físico por credencial](#controle-de-acesso-físico-por-credencial) é uma evolução opcional aprovada para etapa futura.
- **Painel e alertas.** O painel lista pessoas com entrada registrada e sem saída correspondente. Uma entrada em aberto pode decorrer de uma marcação ausente. O sistema sinaliza autorizações vencidas, visitas sem saída registrada e outras inconsistências para conferência.
- **Histórico.** Os profissionais autorizados podem consultar visitas e movimentações anteriores.
- **Integrações futuras.** A escola poderá integrar catracas, cartões, códigos QR e outros meios de identificação.

**Separação dos controles.** A circulação registra passagens pela escola. A frequência escolar registra a presença em cada aula. A jornada dos funcionários tem controle próprio. Uma passagem pela portaria, por si só, não registra presença em aula nem início ou fim de jornada. Uma integração futura poderá compartilhar informações entre esses controles. Para alunos, permanecem válidas as regras de autorização de retirada e de registro de horários excepcionais.

##### Regularização e controle da portaria

- **Painel da portaria.** A equipe dispõe de pesquisa rápida, fotografia quando disponível e comandos para registrar entradas e saídas. Ao tentar registrar uma nova entrada para quem já tem uma entrada em aberto, o sistema alerta sobre a possível duplicidade.
- **Visitas recorrentes.** A equipe reaproveita o cadastro da pessoa e registra cada visita separadamente. A escola pode autorizar o acesso de prestadores e visitantes recorrentes por período determinado.
- **Restrições de entrada.** A gestão pode registrar restrições com vigência configurável. Somente profissionais autorizados podem consultar as informações confidenciais da restrição.
- **Conferência diária.** Ao final do expediente, o sistema apresenta ao responsável um resumo das movimentações e inconsistências. Cada entrada sem saída correspondente gera uma pendência de conferência. O encerramento diário mantém o registro aberto até a regularização, sem atribuir um horário presumido de saída.
- **Correção e histórico.** Funcionários autorizados podem corrigir movimentações manualmente mediante justificativa. O histórico preserva o registro original e cada correção, com a justificativa, o responsável, a data e a hora da alteração.
- **Relatório de circulação.** Os profissionais autorizados podem emitir relatórios por período, pessoa, categoria e situação da movimentação.

##### Permissões operacionais da portaria

A matriz define o padrão para profissionais autorizados na instituição. A direção pode ampliar ou reduzir permissões individuais. A coluna Gestão respeita as alçadas da direção e suas delegações.

| Ação | Portaria | Secretaria | Gestão |
| --- | --- | --- | --- |
| Consultar identificação e fotografia | Sim | Sim | Sim |
| Registrar entradas e saídas | Sim | Sim | Sim |
| Cadastrar visitantes | Sim | Sim | Sim |
| Cadastrar funcionários | Não | Sim | Sim |
| Emitir crachás | Não | Sim | Sim |
| Consultar autorização de entrada | Sim | Sim | Sim |
| Conceder autorização temporária de entrada | Não | Sim | Sim |
| Cadastrar restrições de entrada | Não | Não | Sim |
| Corrigir registros anteriores | Não | Sim | Sim |
| Consultar relatórios completos de circulação | Não | Sim | Sim |
| Realizar conferência diária | Sim | Sim | Sim |
| Administrar permissões | Não | Não | Sim |

A portaria utiliza uma interface simplificada, limitada às ações autorizadas. Diante de uma restrição, a equipe vê a orientação necessária para agir e os motivos confidenciais permanecem restritos. O perfil de portaria não concede acesso a notas, pareceres ou outras informações pedagógicas. O histórico identifica o usuário responsável por cada operação.

Emitir um crachá ou autorizar uma entrada temporária não concede, por si só, permissão para configurar portas ou liberar ambientes específicos.

##### Cadastro e acesso de funcionários

A escola cria contas para os funcionários que precisam acessar o sistema e pode delegar essa tarefa à secretaria ou à coordenação. O funcionário recebe o acesso inicial e define sua própria senha no primeiro acesso. A direção pode ativar, suspender ou encerrar o vínculo na instituição, preservando o histórico profissional e a autoria dos registros. A delegação do cadastro respeita os limites de administração de permissões definidos pela direção.

##### Prevenção de cadastros duplicados

Antes de criar um cadastro de aluno ou funcionário, o sistema consulta os registros da própria instituição, inclusive os de pessoas com vínculos encerrados. A conferência considera o CPF quando disponível e a combinação de nome completo e data de nascimento. A filiação pode ajudar a distinguir homônimos quando necessário.

Se houver uma possível correspondência, o sistema alerta o profissional autorizado para que confira o cadastro anterior. Se confirmar que é a mesma pessoa, o profissional pode utilizar o cadastro existente e iniciar o novo vínculo, preservando o ID interno e o histórico. Se forem pessoas diferentes, os cadastros permanecem separados. O sistema nunca une cadastros automaticamente pela semelhança dos dados.

##### Matrícula funcional

Cada funcionário recebe um número de matrícula funcional na instituição, independente do ID interno do cadastro e do login. A geração usa a data de admissão, mesmo quando o cadastro é feito posteriormente. Enquanto o vínculo permanecer ativo, mudanças de área, setor ou cargo, progressões, promoções e acúmulo de funções preservam o mesmo número.

A matrícula funcional usa o formato **F-AAAADDMM-NNN**, com a data de admissão e uma sequência diária por instituição, iniciada em 001 e com pelo menos três algarismos. Para 15 de março de 2027, as duas primeiras admissões recebem F-20271503-001 e F-20271503-002. A sequência de funcionários é independente da sequência de alunos (seção 4). Quem estuda e trabalha na mesma instituição mantém uma matrícula para cada vínculo. Para admissões na mesma data, a sequência distingue os registros pela ordem de confirmação. Em confirmações simultâneas, cada reserva deve produzir um número único.

**Readmissão.** Quando o funcionário retorna à mesma instituição após o encerramento do vínculo, o sistema preserva o ID interno e todo o histórico profissional. O novo vínculo recebe outra matrícula com o prefixo F de funcionário e a data da readmissão. A matrícula encerrada permanece no histórico e nunca pode ser reutilizada, nem pela mesma pessoa.

##### Profissionais externos e serviços especializados

O módulo é opcional. A escola pode cadastrar profissionais externos, registrar encaminhamentos e acompanhar as devolutivas sem conceder acesso à plataforma.

- **Cadastro.** A escola registra o vínculo externo independentemente do quadro de funcionários. O cadastro identifica a especialidade, a instituição vinculada e o registro profissional, quando aplicável. Pode abranger psicólogos, psicopedagogos, fonoaudiólogos, enfermeiros, consultores e outros profissionais.
- **Encaminhamentos e devolutivas.** A equipe autorizada registra o [encaminhamento externo](#encaminhamentos-externos-e-devolutivas) pela especialidade ou pelo profissional escolhido pela família e acompanha a devolutiva correspondente. Quando a resposta chega fora da plataforma, a própria equipe pode registrar seu recebimento.
- **Acesso temporário.** Se a escola autorizar acesso, define o período e os alunos ou casos que o profissional pode consultar. A autorização vale apenas na instituição que a concedeu. O sistema revoga automaticamente os acessos concedidos ao fim do prazo ou do vínculo, preservando os de outros vínculos ativos.
- **Permissões.** A escola autoriza separadamente o registro de atendimentos, orientações e pareceres e a inclusão de documentos. O acesso a um caso preserva as restrições específicas dos documentos e das informações de saúde.
- **Histórico e guarda.** O sistema registra consultas, inclusões e alterações com autoria, data e hora. Após o encerramento do vínculo, a instituição preserva os registros e sua autoria conforme as regras de retenção aplicáveis a cada tipo documental.

##### Referências e propostas complementares

**Cruzamento de 16/12/2026.** Referência consultada para análise interna: *101 Deveres da Gestão e Equipe Pedagógica Escolar*. As duas partes repetem a página 39. A sequência recebida salta da página 75 para a 77. O dever 76 ficou sem verificação. Os números abaixo identificam os deveres do material, não os códigos D01–D50 do projeto.

| Referência | O que o Castilho já prevê | Complemento em avaliação |
| --- | --- | --- |
| Módulos 1–3, deveres 01–18 | Planejamento, delegação, calendário e histórico de responsabilidades. As decisões de [reuniões pedagógicas](#reuniões-pedagógicas-e-alinhamento-da-equipe) podem gerar tarefas para revisão na reunião seguinte. | — |
| Módulo 4, 19–28 | Registro de horários, entradas, saídas e ocorrências e [passagem de turno](#passagem-de-turno-e-continuidade-das-atividades) sem duplicar pendências. | — |
| Módulos 5–6, 29–55 | Indicadores de aprendizagem, intervenções, atendimentos, conselho e [compartilhamento entre equipes](#compartilhamento-de-informações-entre-equipes) com separação entre apoio ao docente e acompanhamento do aluno. | — |
| Módulos 7–8, 56–71 | Rotinas do diário, planejamento por turma e [projetos com responsáveis e relatório de execução](#projetos-pedagógicos-e-atividades-complementares). | Avaliar as escalas administrativas além das reservas e dos recursos já previstos para projetos. |
| Módulo 9, 72–75 e 77–79 | Central de Comunicações, ciência por comunicado e [orientações institucionais](#orientações-e-procedimentos-institucionais) com vigência, versões e destinatários. | — |
| Módulo 10, 80–86 | Atendimento, encaminhamentos e encerramento automático após a última pendência, incluindo o [retorno à família](#retorno-à-família-após-atendimento) quando assumido. | — |
| Módulo 11, 87–101 | Ocorrências, sigilo, intervenções, histórico e [revisão de procedimentos](#revisão-de-procedimentos-e-melhoria-contínua) após casos recorrentes ou complexos. | — |

O [exercício de equipe](guia-apoio-pedagogico.md#7-exercício-de-equipe) permite discutir esses limites antes de fixar permissões. As propostas não autorizam novos acessos nem tornam os exemplos etapas obrigatórias.

### Alterações após o fechamento

Depois de fechado o planejamento, uma mudança nas regras do perfil pedagógico exige autorização da direção ou da instância superior habilitada. A coordenação indica o alcance e se a regra valerá para o futuro ou também para avaliações realizadas. A direção valida essa combinação. O alcance pode reunir uma ou todas as disciplinas de uma turma, de uma etapa (Fundamental I, Fundamental II ou Médio) ou da escola inteira.

Alterar critérios durante o ano pode modificar notas já lançadas. A orientação é alertar sobre o risco desde o planejamento. Antes de replicar retroativamente, destacar o alcance e as consequências, colher a confirmação de responsabilidade e assegurar um backup restaurável das regras e notas anteriores. Se o backup falhar, o recálculo deve aguardar. Resultados que exigirem correção manual devem ser identificáveis. Autorização, edição e eventual restauração entram no histórico.

O calendário de lançamentos é uma decisão distinta. A escola pode mantê-lo aberto até o fim do ano. Enquanto aberto, cada professor edita seus lançamentos. Após o encerramento, o professor comunica a necessidade de correção. A coordenação habilitada pode corrigir um lançamento específico. Se optar por **reabrir o período**, a liberação vale para todos os professores daquele período, cada um em seu âmbito de atuação. Na reabertura, a data de encerramento dos lançamentos é opcional. Se informada, vale a regra dos prazos definidos apenas por data: o dia final inclui todo o minuto das 23h59, no horário local da escola. Por exemplo, com fechamento programado para 30 de junho, os professores podem lançar até 23h59 do dia 30. Às 00h00 de 1º de julho, o sistema encerra os lançamentos, inclusive quando ainda há notas esperadas em branco. Enquanto alguma dessas lacunas estiver sem justificativa, o fechamento oficial fica pendente. A coordenação pode registrar as justificativas com os lançamentos dos professores já encerrados. Se a data de encerramento ficar em branco, o período permanece aberto até a coordenação encerrá-lo manualmente. Aberturas, encerramentos e edições têm histórico, incluindo autoria, momento e, nas edições, valor anterior e novo.

### Fechamento oficial do período

1. **Registro pelo professor.** Enquanto os lançamentos estiverem abertos, o professor pode justificar as pendências sob sua responsabilidade. Para uma nota em branco, pode registrar que o aluno não compareceu ou indicar uma falta já justificada. O registro de N/C segue para análise da coordenação conforme a seção 3.
2. **Conferência pela coordenação.** O sistema apresenta as pendências do período e as justificativas registradas, com identificação do autor. A coordenação pode completar as justificativas, inclusive em lote quando o motivo for comum. Qualquer pendência sem justificativa impede o fechamento oficial, inclusive uma nota esperada em branco ou uma chamada por fazer. Para aula ministrada, a chamada pendente bloqueia o fechamento oficial mesmo com justificativa de atraso. A coordenação pode regularizar a frequência ou reabrir o período de lançamentos conforme a seção 1.
3. **Confirmação expressa.** Quando todas as aulas ministradas tiverem chamada registrada e as demais pendências estiverem justificadas, o sistema mostra o período, os itens e os respectivos motivos, identifica o responsável pelo fechamento e permite à coordenação acrescentar um parecer. Antes de concluir, pergunta, por exemplo, “Confirma o encerramento do 2º trimestre com base nas justificativas apresentadas?”.
4. **Histórico.** A confirmação registra o período, o responsável, a data e a hora, as pendências abrangidas, as justificativas com sua autoria e o parecer, se houver. Uma nota em branco continua sem valor.

## 2. Calendário, envio das provas e pendências de notas

### Publicação da agenda escolar

A escola escolhe quando os eventos ficam visíveis ao público autorizado.

- **Imediata (padrão).** O evento fica visível assim que é cadastrado.
- **Manual.** A coordenação prepara a agenda e decide quando publicá-la.
- **Programada.** A coordenação define a data de divulgação. O sistema publica o evento nessa data. Por exemplo, uma reunião marcada para 20 de março pode ficar visível a partir de 1º de março.

### Calendário de provas e pendências

- Na configuração pedagógica inicial, a seção **Avaliações** permite à coordenação escolher entre gerir provas e notas com calendário de provas ou gerir provas e notas sem exigir datas de aplicação. Com o calendário ativo, a coordenação pode agendar avaliações, reposições, recuperações e casos excepcionais em datas ou intervalos definidos pela escola. Pode liberar à secretaria a consulta aos agendamentos para orientar o aluno quando a coordenação estiver indisponível. A gestão das notas cabe à coordenação, e cada professor lança as notas das disciplinas e turmas que lhe foram atribuídas. A permissão de consulta da secretaria se limita à agenda. No modo sem calendário, a escola pode registrar avaliações e lançar notas sem data de aplicação. As cobranças automáticas que dependem do agendamento ou do fim da janela da prova só se aplicam no modo com calendário e com a respectiva data definida.
- Com a gestão de datas habilitada, a coordenação define a data de aplicação e a segunda chamada de cada prova de forma independente. Para os prazos de entrega, pode indicar um horário-limite. Pode preencher o calendário no início do ano, completar os campos depois ou alterar uma data ou um prazo específico ao longo do ano. Quando só há data, vale até as 23h59 no horário local da escola. Se houver horário-limite explícito, vale o horário configurado.
- Para a avaliação original, a coordenação pode definir o dia ou estabelecer uma janela e permitir que o professor escolha a data dentro dela. Se a prova precisar ocorrer fora dessa janela, cabe à coordenação marcar a data. Se o prazo terminar sem escolha, o painel da coordenação não sinaliza “Data pendente”. Uma pessoa autorizada da gestão pode alterar data já publicada mediante justificativa. Se apenas a data mudar, a prova mantém o status que já tinha, inclusive “Envio informado”, “Recebida” ou “Aprovada”. O histórico guarda data anterior, nova data, motivo, autoria e momento da alteração.
- Após a publicação, o público autorizado vê a data atual, planejada ou definida. A escola escolhe se divulga também a mudança e seu motivo. Alunos e professores podem ver apenas a data vigente. Avisos automáticos por canais externos ficam para avaliação futura.
- Agendar a prova abre para o professor a pendência de envio da avaliação. A proposta inicial é acompanhar a entrega pelo painel, aproveitando o canal que a escola usa, como e-mail. O professor pode indicar **em elaboração** ou **envio informado**. A coordenação pode marcar **recebida** e **aprovada**. A informação do professor indica à coordenação qual envio conferir.
- Ao devolver uma prova, a coordenação registra o pedido. O professor vê **Ajustes solicitados** e o texto do pedido no painel. Ele revisa a prova, reenvia pelo canal da escola (por exemplo, e-mail) e informa o reenvio no painel. Isso encerra a pendência de ajuste do professor e devolve a prova à coordenação para conferência. O histórico preserva o pedido e o reenvio.
- Prever o cadastro e o disparo de mensagens por e-mail para apoiar esse fluxo. O aviso ao professor e a entrega do arquivo da prova são ações distintas. Em cada pedido de ajustes, a opção de avisar o professor por e-mail vem habilitada. Ao registrar o pedido, o sistema envia o aviso, salvo se a coordenação desativar a opção para aquele pedido. O pedido aparece no painel em ambos os casos.
- Ao lançar a primeira nota da avaliação naquela turma, a cobrança de envio e conferência da prova é encerrada nos painéis do professor e da coordenação, mesmo que as etapas anteriores tenham sido puladas. O histórico preserva os estados efetivamente registrados. N/C é registro de ausência e segue para análise da coordenação. Se toda a turma tiver N/C, a coordenação pode encerrar manualmente a cobrança de entrega daquela prova, preservando os encaminhamentos individuais de justificativa e eventual reposição.
- Ao fechar o bimestre, trimestre, semestre ou outro período letivo, a coordenação encerra as cobranças operacionais vinculadas ao período. No fechamento, o sistema deve mostrar à coordenação os lançamentos esperados que ficaram em branco. Cada lacuna precisa ter uma justificativa registrada para a ausência do lançamento. Quando o motivo é comum, a coordenação registra a justificativa uma única vez e a aplica aos lançamentos dos alunos afetados. Cada campo permanece em branco, com vínculo à justificativa no histórico do respectivo aluno.
- A coordenação pode estabelecer prazo para lançar notas. Cada nota ainda por lançar aparece como pendente e só passa a constar como atrasada após o vencimento do prazo. Atrasos aparecem para o professor responsável e para a coordenação, que poderá consultar o resumo por avaliação, os alunos envolvidos e o registro que requer atenção.
- **Gatilho individual:** terminou o período agendado e um aluno está sem nota e sem registro de falta. O professor deve informar o ocorrido. Se o aluno fez a prova, lança a nota. Se faltou, registra **N/C — Não compareceu**. Foi sugerido oferecer essa ação no próprio campo de nota, inclusive pelo botão direito. O N/C encaminha a situação para a coordenação pedagógica.

## 3. Ausência, justificativa e segunda chamada

No planejamento, a escola estabelece o prazo para apresentar a justificativa da falta à prova original e os prazos para realizar reposições e recuperações. Para justificar a ausência, a escola escolhe a quantidade de dias e se a contagem usa dias úteis ou corridos. A contagem começa no dia seguinte ao da prova. Em dias corridos, esse é o primeiro dia contado; em dias úteis, conta-se o primeiro dia útil a partir dessa data.

A justificativa deve ser registrada para análise da ausência. Se o aluno faltou à prova e a data está coberta por um atestado já registrado no diário, a coordenação pode vincular a justificativa existente à falta naquela avaliação. A família apresenta o documento uma única vez. A coordenação decide sobre a segunda chamada conforme as regras da escola.

Na configuração das reposições, a escola define se admite justificativa sem comprovante. Por padrão, exige comprovante para conceder a segunda chamada. A escola pode adotar outro critério ou aceitar o relato da família após análise da coordenação. O encaminhamento fica no histórico da ausência.

Se o prazo para apresentar a justificativa vencer sem registro, o painel sinaliza “Prazo vencido — aguarda decisão da coordenação”. A coordenação avalia o caso conforme as regras da escola. O vencimento, por si só, não atribui zero. Uma justificativa entregue no prazo e ainda em análise permanece identificada como tal.

A coordenação pode aceitar uma justificativa apresentada fora do prazo. A escola pode receber e analisar a justificativa pelos canais que já utiliza. Para atualizar a pendência, basta registrar o encaminhamento e o motivo no histórico. Essa exceção dispensa um fluxo próprio de solicitação e aprovação no sistema.

- A escola pode adotar controle de presença em prova, com ata impressa para assinatura ou registro virtual pelo professor. Uma ata ou registro ainda por concluir também pode gerar pendência. Uma ocorrência durante a prova, como a saída antecipada de um aluno, pode ser registrada pelo professor conforme as permissões da escola.
- Professor ou coordenação podem registrar a justificativa recebida, conforme autorização. Inicialmente cabe à coordenação analisar a situação. Uma ausência aguardando análise continua pendente. Na política descrita, que a escola pode adotar, a falta justificada dá direito à reposição e a falta **considerada injustificada após análise** recebe zero. A decisão e suas alterações têm histórico.
- Por padrão, a coordenação pedagógica prevê as datas de reposição no planejamento, junto com as avaliações originais. A escola pode fazer o agendamento manualmente ou permitir que o aluno, depois da aprovação da justificativa, escolha uma data disponível e solicite a reposição na plataforma.
- A coordenação escolhe por ano letivo se o pedido requer confirmação manual (padrão recomendado) ou automática. Na modalidade manual, a coordenação gere os pedidos dos alunos e confirma as vagas. O limite de vagas por data é opcional. A coordenação pode defini-lo conforme as salas disponíveis ou deixar a data sem limite cadastrado. O aluno distingue um pedido aguardando confirmação de um agendamento confirmado. Em casos excepcionais, a coordenação pedagógica ou psicopedagógica que acompanha o aluno pode agendar conforme suas permissões. Esse agendamento aparece **confirmado** ao aluno. A equipe trata a comunicação com o professor.
- A escola pode oferecer reposição por prova ou uma única segunda chamada para várias avaliações. Define no planejamento se ela cobre uma, duas ou todas as notas faltantes elegíveis e quais avaliações abrange. Uma única segunda chamada gera **um resultado**, aplicado a cada nota abrangida. Se os pesos forem diferentes e houver limite, a escola define previamente qual avaliação pode ser reposta.

- Se o aluno também faltar à segunda chamada, a escola segue o procedimento definido no PPP. Pode conduzir o caso fora da plataforma e deixar o resultado da reposição em branco. Se optar pelo rastreamento, a coordenação analisa a segunda ausência no histórico da avaliação original. O campo em branco indica ausência de resultado; dele não se deduz nota zero nem nova reposição. No fechamento do ano, a escola pode abrir uma excepcionalidade e registrar a justificativa e a decisão no histórico. O detalhamento desse fluxo excepcional fica para uma etapa posterior.

## 4. Composição das avaliações, médias e recuperação

- A coordenação define quantas avaliações compõem o período e a escola lhes dá os nomes que utiliza, como AV1, Nota 2, Parcial, Global, Simulado, Segunda chamada ou Recuperação bimestral. O tipo e as regras de cada avaliação são configuráveis, independentemente do rótulo exibido.
- No planejamento, a coordenação escolhe o regime bimestral, trimestral ou semestral, quantas avaliações serão realizadas e quantas notas compõem o resultado de cada período. A escola escolhe a escala de 0 a 10 ou de 0 a 100. A média mínima de aprovação é definida **por etapa de ensino** e aplicada a cada disciplina daquela etapa.
- A composição tem dois níveis independentes. No primeiro, as notas das avaliações compõem a média da disciplina no período. No segundo, as médias oficiais dos períodos compõem a média anual da disciplina. Nos dois níveis, o sistema preenche pesos iguais, equivalentes à média simples. Durante o planejamento, a coordenação pode manter essa distribuição ou escolher média ponderada e atribuir os pesos de cada avaliação ou de cada período. Encerrado o planejamento, os pesos ficam bloqueados para edição ordinária (ver seção 1 sobre alterações excepcionais de regras).
- Para novos perfis, a média oficial vem configurada com **duas casas decimais**. O cálculo preserva a precisão intermediária e arredonda a média oficial pelo método de metade para cima. O boletim exibe essa média e o sistema usa exatamente o mesmo valor para verificar o mínimo da disciplina. Com mínimo 7,00, uma média calculada de 6,995 resulta em 7,00 e atinge o critério de nota. A política histórica de cada escola permanece vinculada aos respectivos resultados.
- No planejamento, a escola escolhe o máximo de casas decimais aceitas no lançamento individual de notas: zero, uma ou duas. Com duas casas permitidas, o professor pode lançar 8, 8,7 ou 8,75.
- A recuperação pode atuar sobre a menor nota, um conjunto de notas ou a média, segundo a configuração da escola. Em todos os casos prevalece o melhor resultado. Se a nota anterior for 5 e a recuperação for 4, preserva-se o 5 e registra-se o resultado da recuperação.
- Uma avaliação pode ser composta de partes, com indicação do valor de cada uma e de quais são obrigatórias. Em uma AV2 composta por prova de 7 pontos e atividade de 3, faltar à prova obrigatória gera N/C **na parte da prova** e pendência para análise. Os pontos obtidos na atividade permanecem registrados.
- A escola configura por avaliação se aproveitará a atividade na reposição. Se aproveitar, a prova mantém seu peso original. Se o aluno perdeu ambas as partes e tiver direito à reposição, ela vale 100% da avaliação. Se o aluno fez a atividade e a escola opta por desconsiderá-la, a reposição vale por padrão o total da avaliação (10 no exemplo). A escola pode escolher manter apenas o valor original da prova (7 no exemplo). Nesse caso os 3 pontos da atividade são perdidos e a nota máxima possível nessa reposição é 7 de 10.

### Média parcial e pontos para alcançar a meta

Durante o ano, o aluno consulta a própria média parcial por disciplina. Professor e coordenação acompanham os alunos do seu âmbito de atuação. A parcial usa as médias oficiais dos períodos concluídos e seus respectivos pesos. Indicar quantos períodos entraram no cálculo, por exemplo, “2 de 4 bimestres”. Antes do primeiro resultado, indicar que se aguarda uma média de período.

Para acompanhamento, professor e coordenação veem quanto ainda falta para atingir a meta anual de nota. A coordenação escolhe se o aluno também verá essa projeção. Com pesos iguais, a meta acumulada é a média mínima multiplicada pelo número de períodos. Subtrair a soma das médias já obtidas e, se o saldo for positivo, mostrar o total a somar nos períodos restantes. Com três trimestres, meta 7 e primeiro resultado 7, faltam 14 nos outros dois. Com quatro bimestres e meta 7, o alvo é 28: com 14 acumulados faltam 14; com 20 faltam 8.

Com pesos diferentes, calcular a parcial dividindo a soma ponderada dos resultados concluídos pela soma de seus pesos. Para a projeção, subtrair da meta multiplicada pela soma de todos os pesos a soma ponderada já obtida. Havendo períodos restantes com peso, dividir o saldo positivo pela soma desses pesos para mostrar a média ponderada necessária neles. Se a meta acumulada já tiver sido alcançada, o saldo a alcançar é zero. A projeção usa a meta nominal; a decisão oficial segue o arredondamento da escola.

Depois do último período, mostrar a diferença em relação à meta como resultado do ano. Por exemplo, quatro médias bimestrais que somam 25,20 dão média anual 6,30. Para a meta 7,00, a diferença é 0,70 na média ou 2,80 na soma dos quatro bimestres, com pesos iguais. A nota exigida em eventual recuperação depende da regra própria dessa avaliação.

### Prova final por disciplina

No planejamento, a escola define a média de aprovação por etapa, aplicada a cada disciplina. Por padrão, todo aluno cuja média anual na disciplina ficar abaixo dessa meta tem direito à prova final. No modo de configuração manual, a coordenação pode estabelecer uma média anual mínima de acesso à final.

No modelo ponderado, a escola define no planejamento o peso da média anual, o peso da prova final e a média exigida para aprovação após a final. Os pesos somam 100%. Uma escola pode usar 60% para a média anual e 40% para a prova e escolher, por exemplo, meta 5,00, 6,00 ou 7,00 na escala de 0 a 10. Essa meta pode diferir da exigida para aprovação direta.

O sistema deverá gerar uma tabela de referência por média anual a partir da política da escola. Com pesos expressos como frações, o resultado após a final é (média anual × peso anual) + (nota da prova × peso da prova). Para peso da prova positivo, a nota que alcança exatamente a meta antes do arredondamento é (meta − média anual × peso anual) ÷ peso da prova. Exemplo: com média anual 6,30 e pesos 60%/40%, a prova precisa render 3,05 para atingir exatamente 5,00; 5,55 para 6,00; ou 8,05 para 7,00.

O aluno vê a menor nota da prova que o professor pode lançar e que resulta em aprovação, considerando a precisão de entrada e o arredondamento da média oficial. No exemplo acima, com lançamento em centésimos e meta 6,00, o aluno vê **“Nota mínima para aprovação: 5,54”**. A explicação fica disponível para consulta. Com 5,54 na prova, a média ponderada é 5,996 e arredonda para 6,00. Com 5,53, a média é 5,992 e arredonda para 5,99. A nota de referência que atinge a meta antes do arredondamento é 5,55.

### Cadastro do aluno, carômetro e número de matrícula

Antes de criar o cadastro do aluno, aplicar a conferência de possíveis duplicidades da seção 1.

#### Matrícula e documentação escolar

**Pré-matrícula.** A escola pode cadastrar candidatos, acompanhar interessados e reservar vagas. A pré-matrícula e a reserva não geram número oficial de matrícula. Para um novo vínculo, o sistema gera o número somente na efetivação, usando a data da matrícula efetiva.

**Lista de espera.** A escola organiza os candidatos por ano letivo, série, turma e turno e configura os critérios de prioridade.

**Documentação obrigatória.** A escola define os documentos solicitados por etapa de ensino. Para cada aluno, a secretaria acompanha a situação de cada documento separadamente. As opções são **Entregue**, **Pendente**, **Em análise**, **Recusado** e **Dispensado mediante justificativa**.

**Matrícula com pendências.** Conforme as regras aplicáveis, a escola pode permitir a efetivação da matrícula com documentos pendentes. Nesse caso, define prazos de regularização e alertas para a secretaria e os responsáveis. A pendência documental continua em acompanhamento após a efetivação.

**Rematrícula.** Os responsáveis podem iniciar a rematrícula pelo portal, reaproveitar os dados anteriores e atualizar o cadastro. A secretaria valida a solicitação. A rematrícula anual mantém o número de matrícula durante a continuidade do vínculo.

**Emissão de documentos escolares.** A escola poderá personalizar os modelos da ficha de matrícula, das declarações de matrícula, frequência, escolaridade e transferência e do histórico escolar. Os campos, modelos e requisitos próprios de cada documento serão detalhados nas respectivas especificações.

#### Gestão de vagas e turmas

- **Capacidade.** A escola define a lotação máxima de cada turma, com limites que podem variar por segmento, série e turno.
- **Reservas.** A escola pode configurar prazo de reserva e avisos de vencimento e prorrogar a validade.
- **Excedente.** Se uma matrícula ultrapassar a capacidade configurada, o sistema alerta a equipe. Uma exceção exige autorização superior e justificativa, respeitados os limites aplicáveis.
- **Enturmação.** A equipe pode realizar toda a distribuição manualmente. Se desejar, pode solicitar sugestões automáticas de distribuição equilibrada, considerando vagas, turnos e critérios pedagógicos da instituição.
- **Remanejamento em lote.** A coordenação e a secretaria autorizada podem mover vários alunos entre turmas, preservando os registros acadêmicos e o histórico de cada movimentação. Aplicam-se as regras de mudança de turma desta seção.
- **Próximo ano letivo.** No planejamento, a escola pode copiar e editar a estrutura anterior de séries, turmas, turnos, disciplinas e capacidades. Copiar a estrutura é uma operação distinta da rematrícula dos alunos.

#### Painel de matrículas, vagas e enturmação

A secretaria e a gestão acompanham visualmente os totais e as situações críticas. O painel diferencia pessoas, processos e vagas. Uma pessoa com pré-matrícula e reserva pode aparecer em ambos os indicadores, mas conta uma única vez no total de pessoas do recorte.

| Grupo | Indicadores |
| --- | --- |
| Cadastro e ingresso | Alunos cadastrados, registros de pré-matrícula, candidatos distintos pré-matriculados, reservas e candidatos em espera. |
| Matrícula e enturmação | Matrículas efetivadas, alunos enturmados e matriculados ainda sem turma. |
| Ocupação | Capacidade, vagas ocupadas, reservadas e disponíveis, percentual de ocupação e excedentes por turma e turno. |
| Atenção da equipe | Destacar automaticamente turmas acima da capacidade, matriculados sem turma, reservas próximas do vencimento, pendências documentais vencidas, possíveis duplicidades cadastrais e séries com demanda superior às vagas. |

Os alertas críticos seguem as prioridades definidas pela escola. A edição manual da enturmação deve permanecer acessível mesmo quando houver sugestões de distribuição.

**Consulta e ações.** Cada indicador abre os registros correspondentes e as ações autorizadas. O painel oferece filtros por ano letivo, segmento, série, turma, turno, período de matrícula e situação cadastral.

**Disponibilidade.** Por padrão, uma reserva ativa reduz o saldo disponível sem aumentar o total de matriculados. Ao efetivar a matrícula, a mesma vaga passa de reservada a ocupada. No vencimento, a escola escolhe entre liberar a vaga automaticamente ou mantê-la bloqueada até a confirmação da secretaria.

**Matrícula sem turma.** A escola pode efetivar a matrícula por série e turno e distribuir os alunos entre turmas depois. A vaga já conta como ocupada na série e no turno. A enturmação aloca essa vaga na turma escolhida sem descontá-la pela segunda vez. Na especificação, revisar o vínculo com a turma previsto no [modelo de dados](projeto/03-modelo-de-dados.md) para admitir essa etapa intermediária.

**Comparativos e exportação.** Gráficos por ano letivo mostram o crescimento ou a redução das matrículas, a procura por segmento e as taxas de rematrícula. Os usuários autorizados podem imprimir os indicadores e relatórios e exportá-los em PDF e Excel, respeitando as permissões institucionais.

#### Responsáveis e pessoas autorizadas por aluno

Cada aluno pode ter vários responsáveis. Uma mesma pessoa pode estar vinculada a vários alunos e acumular atribuições diferentes em cada vínculo.

| Tipo de vínculo | Atribuição |
| --- | --- |
| Responsável legal | Representação legal do aluno. |
| Responsável pedagógico | Acompanhamento acadêmico. |
| Responsável financeiro | Mensalidades e cobranças. |
| Contato de emergência | Contato em situações emergenciais. |
| Pessoa autorizada para retirada | Autorização para buscar o aluno. |

As permissões são definidas para cada vínculo entre pessoa e aluno e respeitam as restrições de acesso e as decisões judiciais aplicáveis. Por exemplo, a autorização para buscar um aluno não se estende automaticamente ao irmão. Ser contato de emergência, por si só, não dá acesso às notas ou às cobranças.

#### Contatos de emergência

A escola pode cadastrar vários contatos de emergência por aluno e definir a ordem de prioridade para acioná-los. Para cada contato, o cadastro permite informar nome, parentesco ou vínculo com o aluno, telefone principal, telefone alternativo e observações sobre disponibilidade.

A equipe autorizada pode consultar os contatos em ordem de prioridade no perfil do aluno, inclusive por um atalho no carômetro digital. O acesso ao carômetro, por si só, não libera os contatos. A equipe pode registrar cada tentativa de contato e o respectivo resultado no histórico do aluno.

A condição de contato de emergência não autoriza a retirada do aluno da escola. Essa autorização é registrada separadamente para cada aluno.

#### Autorizações de retirada do aluno

A escola pode registrar uma autorização para cada pessoa e aluno, com nome, documento de identificação, fotografia opcional, telefone e vínculo com o estudante.

- **Permanente.** Vale até a revogação ou o encerramento do vínculo escolar.
- **Temporária.** Vale durante o período definido.
- **Pontual.** Vale na data indicada.

A equipe autorizada consulta as permissões de retirada no perfil do aluno ou pelo carômetro digital. A escola pode habilitar pedidos de autorização pelos responsáveis legais no portal. O pedido só passa a valer após validação institucional. O histórico preserva concessões, alterações e revogações. A autorização identifica quem pode buscar o aluno. A saída efetiva fora do horário previsto tem registro próprio na seção 6.

##### Saída desacompanhada e restrições de retirada

A escola pode registrar a autorização dos responsáveis para o aluno sair sozinho, com período de validade, restrições de horário e possibilidade de revogação. Se a saída ocorrer fora do horário previsto, a equipe também registra o horário efetivo conforme a seção 6.

A escola pode registrar impedimentos específicos de retirada por aluno. O sistema restringe a consulta à equipe autorizada, destaca o alerta para essa equipe durante a conferência de retirada e mantém o histórico das alterações.

#### Transporte do aluno

O cadastro permite indicar transporte próprio, escolar ou público. Quando aplicável, a escola registra empresa ou transportador responsável, motorista, contatos, veículo, placa e pessoas autorizadas a buscar o aluno. A identificação do motorista, por si só, não concede autorização de retirada. O escopo inicial é cadastral.

#### Portal dos responsáveis

Cada responsável acessa o portal com uma única conta por instituição, independentemente de quantos alunos acompanha nela. Pode alternar entre os alunos vinculados sem novo login. Para acessar outra instituição, utiliza o login próprio daquela instituição.

O portal reúne avisos e pendências em um painel consolidado e oferece calendário unificado ou individual por aluno. Conforme as permissões de cada vínculo, o responsável pode acompanhar notas, frequência e tarefas, acessar comunicados e documentos, fazer solicitações e consultar informações financeiras quando autorizado.

O painel e o calendário unificado respeitam as permissões de cada vínculo antes de reunir as informações. Por exemplo, se o responsável tiver acesso financeiro para apenas um dos irmãos, somente as cobranças desse aluno poderão aparecer no painel.

**Atualização cadastral periódica.** A escola pode solicitar que os responsáveis confirmem ou atualizem pelo portal os telefones, endereços, contatos de emergência e autorizações de retirada de cada aluno. A escola valida as informações antes de efetivar as alterações, respeitando as permissões de cada vínculo. As alterações da [ficha de saúde do aluno](#cadastro-restrito-de-saúde-do-aluno) seguem a validação específica da equipe autorizada.

##### Ativação do portal por tipo de vínculo

| Vínculo com o aluno | Acesso padrão ao portal |
| --- | --- |
| Responsável legal | Habilitado para informações acadêmicas. O acesso financeiro exige autorização específica. |
| Responsável pedagógico | Habilitado para informações acadêmicas. |
| Responsável financeiro | Habilitado para consultar cobranças, pagamentos e contratos do aluno conforme a autorização recebida. |
| Contato de emergência | Desabilitado para esse vínculo. |
| Pessoa autorizada para retirada | Desabilitado para esse vínculo. |

A escola pode personalizar as permissões durante o cadastro, respeitando as restrições individuais de cada vínculo. A habilitação por padrão indica o acesso previsto para o vínculo. A escola autoriza a criação do acesso na matrícula ou posteriormente. Se o responsável já tiver conta na instituição, as permissões do novo vínculo passam a valer nessa mesma conta.

O vínculo de responsável legal permite acompanhar a vida acadêmica do aluno, respeitadas as restrições individuais. Somente responsáveis financeiros autorizados pela escola para aquele aluno podem consultar cobranças, pagamentos e contratos no portal. A escola pode autorizar mais de um responsável financeiro por aluno. Uma mesma pessoa pode acumular os vínculos legal, pedagógico e financeiro.

##### Consulta por múltiplos responsáveis financeiros

Quando um aluno tem mais de um responsável financeiro, a escola pode configurar duas modalidades de consulta no portal.

- **Responsabilidade compartilhada.** Todos os responsáveis financeiros autorizados para aquele aluno podem consultar suas cobranças, pagamentos e contratos.
- **Responsabilidade individualizada.** Cada responsável financeiro consulta apenas as cobranças, os pagamentos e os contratos atribuídos a ele. Por exemplo, um responsável acompanha as mensalidades e outro acompanha o material didático e as atividades extracurriculares.

As modalidades definem a visibilidade das informações. As regras de cobrança, parcelamento e rateio serão detalhadas na especificação do módulo financeiro.

#### Carteirinha individual

A escola pode emitir carteirinhas estudantis físicas e digitais, individualmente ou em lote. Pode imprimir as carteirinhas e disponibilizar a versão digital de cada aluno em seu portal.

O modelo padrão inclui o nome e o logotipo da instituição, a fotografia e o nome do aluno, o número de matrícula, a série, a turma, o turno, o ano letivo, a validade e um QR Code para verificação de autenticidade.

A escola poderá personalizar os campos, as cores e o modelo visual. A especificação detalhará essa personalização.

##### Permissões sobre a carteirinha estudantil

A escola pode personalizar as permissões de cada perfil.

| Perfil | Permissões padrão |
| --- | --- |
| Direção e secretaria | Consultar, emitir, renovar e cancelar carteirinhas. |
| Coordenação | Consultar carteirinhas e solicitar emissão. |
| Professor | Consultar o carômetro das próprias turmas. |
| Aluno | Acessar sua carteirinha digital e solicitar segunda via. |
| Responsável | Acessar a carteirinha digital do aluno sob sua responsabilidade e solicitar segunda via. |

A escola decide se aceita solicitações de segunda via pelo portal ou se as recebe exclusivamente pela secretaria.

##### Validade, renovação e segunda via

Por padrão, a validade da carteirinha corresponde ao ano letivo. A escola pode configurar esse período. Após a rematrícula, o sistema gera uma nova carteirinha. A renovação e a emissão de segunda via preservam o número de matrícula do aluno.

Quando o aluno se transfere para outra instituição ou se desliga da escola, o sistema invalida automaticamente a carteirinha. A mudança de turma dentro da mesma escola não caracteriza desligamento.

Em caso de perda ou extravio, a escola pode cancelar a via anterior e emitir uma segunda via com novo QR Code. A consulta pelo código da via cancelada indica que o documento está cancelado. O sistema mantém o histórico das emissões, renovações, cancelamentos e invalidações.

##### Verificação da carteirinha pelo QR Code

- **Consulta pública, sem login.** Exibe apenas o nome da instituição, a confirmação de autenticidade, a validade e a situação da carteirinha. A consulta preserva a identificação do aluno e não revela a situação do vínculo escolar.
- **Consulta interna, com autenticação.** Conforme as permissões do funcionário na instituição, pode exibir fotografia e identificação do aluno, matrícula, série, turma, turno, situação do vínculo escolar e outras informações autorizadas.

A leitura do QR Code por si só não concede acesso aos dados internos do aluno.

#### Carômetro da turma

O carômetro coletivo apresenta a série, a turma e o turno. Para cada aluno, exibe fotografia, nome completo, nome social quando aplicável, número de matrícula e número de chamada. O profissional pode escolher entre grade de fotografias e lista com fotografias.

Profissionais autorizados podem consultar o carômetro na tela, imprimi-lo ou exportá-lo em PDF. O professor tem acesso apenas às turmas em que leciona. A coordenação e a secretaria têm acesso conforme suas atribuições.

#### Cadastro e atualização das fotografias dos alunos

A fotografia é opcional por padrão. A escola pode torná-la obrigatória e solicitar sua atualização a cada ano letivo. Enquanto o aluno estiver sem foto, o sistema exibe uma imagem padrão de identificação.

A escola dispõe de três formas de cadastrar ou atualizar as fotografias usadas na carteirinha individual e no carômetro da turma.

- **Envio individual.** Selecionar um arquivo de imagem existente.
- **Captura direta.** Fotografar o aluno com a câmera do computador, tablet ou celular.
- **Importação em lote.** O sistema associa automaticamente as imagens aos alunos pelo número de matrícula da instituição. O profissional confere as associações antes de confirmar a importação.

O sistema pode oferecer recorte e enquadramento da foto, além de compactação automática para reduzir o espaço de armazenamento.

##### Permissões sobre fotografias dos alunos

| Perfil | Permissões padrão |
| --- | --- |
| Direção, secretaria e coordenação | Consultar, cadastrar e substituir fotografias dos alunos da instituição. |
| Professor | Consultar as fotografias dos alunos das turmas em que leciona. |
| Aluno | Solicitar a atualização da própria fotografia. |
| Responsável | Solicitar a atualização da fotografia do aluno sob sua responsabilidade. |

A escola pode habilitar o envio de fotografias pelos responsáveis no portal. A foto enviada só substitui a atual após aprovação da secretaria. Enquanto a solicitação estiver em análise, a carteirinha e o carômetro continuam exibindo a foto vigente ou, na ausência dela, a imagem padrão.

##### Histórico e conservação das fotografias

Por padrão, o cadastro mantém apenas a fotografia vigente. Quando a nova foto entra em vigor, o sistema descarta a imagem substituída. O histórico preserva a autoria, a data e o horário de cada alteração, mesmo após o descarte da imagem.

A escola pode habilitar a conservação de fotografias anteriores se definir a finalidade e o prazo de retenção. A guarda de documentos já emitidos segue as regras próprias de cada documento.

#### Número de matrícula do aluno

O número de matrícula exibido é distinto do ID interno do aluno, do identificador técnico do vínculo com a turma e do número de chamada. A numeração não substitui as chaves dos registros existentes. O [modelo anterior](projeto/03-modelo-de-dados.md) usava Matricula para o vínculo com a turma. Aplicar o [glossário vigente](constitution.md#2-glossário) ao discutir a jornada.

**Numeração estudantil.** A matrícula usa o formato **A-AAAADDMM-NNN**. Após o prefixo A, vêm o ano, o dia e o mês da matrícula e uma sequência diária por instituição, iniciada em 001 e com pelo menos três algarismos. Para 15 de março de 2027, os dois primeiros alunos recebem A-20271503-001 e A-20271503-002, independentemente das admissões de funcionários na mesma data.

**Concorrência.** A proposta é reservar a sequência ao confirmar a matrícula. Se dois pedidos chegarem juntos, a primeira reserva bem-sucedida recebe o menor número. A especificação técnica deverá garantir uma reserva atômica e a unicidade por instituição, sem depender do relógio do dispositivo ou da data de nascimento. A estratégia para cadastros em dispositivos sem sincronização ainda precisa ser definida.

**Permanência do número de matrícula.** O aluno mantém o mesmo número institucional desde o ingresso até sair da escola ou concluir os estudos na instituição. Rematrículas anuais, mudanças de turma e progressões de série preservam o número exibido no carômetro, mesmo quando o sistema cria um novo vínculo com a turma.

**Reingresso.** Quando o aluno retorna à mesma instituição após o encerramento do vínculo, o sistema preserva o ID interno e todo o histórico acadêmico. O novo vínculo recebe outra matrícula com o prefixo A e a data do reingresso. A matrícula encerrada permanece no histórico e nunca pode ser reutilizada, nem pelo mesmo aluno.

### Perfil do aluno, orientações pedagógicas e prova adaptada

O cadastro distingue a existência de laudo da necessidade de prova adaptada. A escola define as permissões de acesso. A coordenação pedagógica ou um profissional autorizado da equipe pedagógica ou psicopedagógica registra a necessidade de adaptação e as orientações individuais, conforme o encaminhamento recebido. A gestão de tempo adicional de prova fica fora deste fluxo.

O professor autorizado pela escola consulta no perfil do aluno as orientações para atuar em sala e, quando aplicável, as instruções para elaborar a prova adaptada. Podem ser orientações de acompanhamento durante a aula ou de apresentação da avaliação, como tamanho da fonte ou quantidade de alternativas, conforme indicado para aquele aluno. Esse acesso dispensa a consulta ao laudo.

A conferência da versão adaptada é opcional por padrão. A coordenação pode conferir a prova ou encaminhá-la, conforme o caso, à equipe psicopedagógica, aos psicólogos da escola ou à equipe técnica autorizada que acompanha as provas adaptadas.

Quando uma orientação se aplicar a uma disciplina, o profissional responsável indica no texto do parecer qual é a disciplina, em que situação a orientação se aplica e o que o professor deve fazer.

Todos os professores autorizados da turma veem a sinalização junto ao nome do aluno e podem abrir o mesmo parecer, inclusive quando algum trecho trata de outra disciplina. A lista sinaliza a existência do parecer sem expor o diagnóstico.

Na mudança de turma dentro da mesma escola, as orientações vigentes acompanham o aluno. Ao iniciar um novo ano letivo, os professores autorizados da nova turma já podem consultá-las enquanto a revisão está pendente. A equipe pedagógica recebe a pendência e pode confirmar, atualizar ou encerrar cada orientação.

#### AEE e orientações aos professores

Antes de receber o laudo, o professor pode registrar observações pedagógicas sobre o aluno. Essas observações permanecem identificadas como registros escolares, separadas das orientações formais baseadas no documento externo.

Na primeira entrega do Atendimento Educacional Especializado (AEE), a equipe pedagógica autorizada usa o perfil do aluno. Registra a referência ao laudo externo, a indicação de acompanhamento especializado e, quando aplicável, a identificação do acompanhante terapêutico (AT). A equipe resume por escrito apenas as orientações do laudo pertinentes às aulas e avaliações. O laudo e o diagnóstico permanecem restritos. A escola pode aproveitar o mesmo resumo no [PEI](#plano-educacional-individualizado-pei) quando houver.

Ao publicar ou atualizar as orientações, a Central de Comunicações avisa todos os professores autorizados da turma. O aviso informa que há orientações disponíveis e direciona ao perfil. A lista da turma pode usar um ícone discreto com o texto “Ver orientações” ou apenas o texto. O aviso e o ícone não revelam diagnósticos. O professor abre o resumo para consultar as ações recomendadas.

A prioridade é registrar e comunicar essas orientações. O acompanhamento detalhado de atendimentos e os indicadores de execução ficam para uma etapa posterior.

### Publicação de notas

Na configuração pedagógica inicial, a escola escolhe um dos três modos de publicação.

- **Imediata (padrão).** Ao salvar a nota, o professor já a publica.
- **Pelo professor.** O professor salva as notas para conferência e as publica quando concluir a revisão.
- **Pela coordenação.** As notas salvas ficam disponíveis para conferência interna até a coordenação liberá-las.

A publicação torna a nota visível ao aluno e permite incluí-la no boletim parcial. Nos modos manuais, uma nota salva que aguarda publicação já conta como lançada para o controle interno da entrega da prova.

Ao corrigir uma nota já publicada, o sistema registra o valor anterior, o novo valor, o responsável e a data da alteração. A correção segue o modo de publicação escolhido pela escola. Na publicação imediata, o aluno vê o novo valor assim que a correção é salva. Nos modos manuais, o aluno e o boletim parcial continuam com a última nota publicada até que o professor ou a coordenação, conforme a configuração, libere a correção.

### Emissão e atualização dos boletins

A escola pode personalizar as permissões do boletim. Por padrão, cada perfil tem os seguintes acessos.

| Perfil | Permissões padrão |
| --- | --- |
| Direção | Consultar e emitir boletins. Consultar todas as versões anteriores e o histórico das alterações. |
| Coordenação | Consultar e emitir boletins e autorizar correções. Consultar todas as versões anteriores e o histórico das alterações. |
| Secretaria | Consultar e emitir boletins. Consultar versões anteriores somente com autorização da escola. |
| Professor | Consultar apenas as disciplinas que leciona. |
| Aluno e responsáveis | Consultar e baixar apenas a versão publicada mais recente do boletim do próprio aluno em cada período. |

A permissão de emitir boletins, por si só, não permite alterar notas. As correções seguem as regras de fechamento, publicação e histórico de alterações das seções 1 e 4.

Cada boletim corresponde a um aluno e a um período. Quem tem permissão para emitir pode selecionar um aluno ou gerar um lote por turma, série, segmento de ensino ou escola inteira. No lote, pode escolher um PDF único para impressão ou arquivos individuais por aluno.

O sistema sinaliza os alunos com pendências. O responsável pela emissão pode excluí-los do lote ou, com autorização da coordenação, incluir seus boletins parciais. Mesmo quando um aluno aguarda avaliação ou nota, a escola pode emitir os boletins completos dos colegas. Para o aluno com pendência, pode aguardar ou emitir um documento identificado claramente como **Boletim parcial**, inclusive na impressão. Ele apresenta os resultados disponíveis e indica quais avaliações ainda precisam ser realizadas ou quais notas faltam lançar.

Cada emissão identifica sua data. Quando uma correção de nota é publicada após a emissão do boletim, o sistema gera automaticamente uma nova versão datada para o mesmo aluno e período e preserva as versões anteriores no histórico. Enquanto houver pendência, a nova versão continua parcial. Com as avaliações e notas concluídas, pode ser emitido o **Boletim definitivo**.

**Conferência interna e entrega à família.** Enquanto houver nota salva que ainda aguarda publicação, a equipe autorizada pode conferir o boletim internamente. A liberação do definitivo à família exige que todas as notas que o compõem estejam publicadas. A publicação das notas, por si só, não libera o boletim. Essa regra também vale para a entrega pela escola sem portal.

### Publicação dos boletins

A escola escolhe como disponibilizar os boletins aos alunos e responsáveis. Essa configuração é independente do modo de publicação das notas.

- **Manual pela coordenação (padrão).** A coordenação confere o boletim e autoriza a publicação.
- **Automática.** O sistema publica o boletim após o fechamento oficial do período.
- **Agendada.** O sistema publica o boletim na data e no horário definidos pela escola.

Em qualquer modalidade, a publicação de um **boletim parcial** depende de autorização da coordenação e pode ocorrer antes do fechamento oficial. O documento apresenta apenas as notas já publicadas e identifica as pendências.

### Republicação de boletins corrigidos

Se o boletim já foi publicado, por padrão o sistema solicita à coordenação que confirme a republicação da versão corrigida. A escola pode habilitar a republicação automática dos boletins definitivos. Para os parciais, continua valendo a exigência de autorização da coordenação.

Até a liberação da nova versão, o aluno e os responsáveis continuam vendo a última versão publicada. Assim que a versão corrigida é liberada, o sistema a apresenta como vigente e notifica o aluno e os responsáveis sobre a atualização.

### Notas e frequência de aluno recebido por transferência

A coordenação da escola de destino cadastra as notas trazidas da instituição de origem. As notas aproveitadas entram na composição do resultado do aluno na escola de destino. Nesta primeira etapa, quando houver diferença de escala, de pesos ou de períodos, a coordenação faz a equivalência ou ponderação manualmente e registra o valor a aproveitar.

A coordenação registra a carga letiva e a presença informadas pela escola de origem, com o período a que se referem. O histórico de cada ano é preservado. Para a frequência anual, somam-se as horas de presença da origem e do destino dentro do mesmo ano letivo e divide-se pela soma das respectivas horas letivas, sem duplicar períodos. As chamadas no destino começam na data efetiva da nova matrícula. Por exemplo, 180 horas de presença em 200 horas letivas na origem representam 20 horas de ausência já contabilizadas lá. Elas permanecem no histórico de origem; não são lançadas novamente no diário do destino.

### Resumo de transferência de saída

Quando o aluno for transferido para outra escola, o Castilho deve emitir um resumo que identifique o período de matrícula e apresente, até a data efetiva da saída, as notas registradas, as avaliações ainda pendentes, o total de horas letivas e as horas de presença. As pendências aparecem como tais e o histórico do aluno permanece preservado na escola de origem.

### Mudança de turma na mesma série e ano letivo

Ao passar, por exemplo, do 8º A para o 8º B da mesma escola, o aluno continua nas mesmas disciplinas com as notas e a frequência já registradas. A chamada na nova turma começa na data da mudança. No boletim e no total anual, cada nota e cada aula contam uma única vez, preservada a turma de origem do registro. O remanejamento habitual dispensa revisão de equivalências. Se houver uma diferença que exija adaptação, a coordenação faz o ajuste manual com histórico.

### Disciplina cursada em dependência

Nas configurações de partida do planejamento, a escola escolhe onde se aplica a dependência. Pode abranger todos os segmentos, séries e disciplinas, escolher nenhuma oferta ou personalizar a combinação, por exemplo, apenas algumas disciplinas de determinadas séries do Ensino Médio. A abrangência é editável conforme as regras de alteração do planejamento (seção 1). Quando o adota e o aluno avança de série com uma disciplina pendente, ele a cursa em paralelo às disciplinas da nova série durante o período previsto no ano letivo seguinte.

A escola descreve o regime em seu regimento e configura no planejamento o formato de atendimento e quantas disciplinas o aluno pode cursar simultaneamente em dependência, conforme as normas do sistema de ensino aplicável. Uma, duas ou três disciplinas são exemplos; o limite é o adotado pela instituição. A oferta pode ter aulas em horário especial ou assumir a forma de estudo dirigido.

A disciplina é identificada como **dependência**, vinculada à série e ao ano que originaram a pendência. Em qualquer formato, o diário registra o trabalho realizado (aulas ou atividades dirigidas), frequência, avaliações, notas e resultado, como em uma disciplina regular. Por exemplo, os registros de Matemática do 8º ano cursada em dependência ficam distintos dos de Matemática regular do 9º ano.

O aluno em dependência faz as mesmas provas e segue os mesmos critérios de nota e frequência da disciplina regular correspondente. A coordenação pode espelhar a configuração anual das avaliações dessa disciplina no planejamento da dependência do aluno, reaproveitando períodos, avaliações e pesos. As notas obtidas são lançadas no registro da dependência.

### Frequência e resultado final

Se o aluno atingir a média de aprovação, mas ficar abaixo da frequência mínima aplicável à sua etapa e oferta, o sistema sinaliza uma **pendência crítica** à coordenação e bloqueia a consolidação automática do resultado final desse aluno enquanto a pendência estiver aberta. O alerta, por si só, não determina aprovação nem reprovação.

A coordenação pode consultar o histórico de frequência do aluno, corrigir inconsistências e registrar um parecer fundamentado conforme o regimento escolar e a legislação aplicável. O sistema mantém no histórico cada correção e decisão, com identificação do responsável, data e justificativa.

Após a correção, se a frequência atingir ou superar o mínimo exigido, o sistema encerra automaticamente apenas a pendência de frequência. Os demais critérios de aprovação continuam valendo. Se a frequência permanecer abaixo do mínimo, a pendência fica aberta até a deliberação da instância competente. Em ambos os casos, o sistema preserva o histórico.

### Conselho de Classe e perfil pedagógico do estudante

A escola configura a instância competente conforme as normas do sistema de ensino e seu regimento. Por disciplina, o registro identifica quem deliberou, por exemplo, a coordenação pedagógica, a direção em conjunto com a coordenação, ou o corpo de professores. Por padrão, a coordenação registra no sistema o resultado de cada estudante. Quando a secretaria responde pela ata, a escola pode atribuir a ela esse registro. A escola configura a atribuição conforme as permissões por função previstas no planejamento.

No planejamento, a escola pode definir os participantes habituais do Conselho de Classe. Ao preparar a ata, o responsável recebe essa lista pré-preenchida e a ajusta para registrar quem esteve presente naquela reunião. O ajuste vale apenas para essa ata.

A escola poderá convocar os participantes pela plataforma. Esse recurso é opcional e de baixa prioridade, pois a escola pode preferir comunicar a reunião diretamente pelo WhatsApp.

No fluxo definido para o Castilho, todo estudante cujo resultado acadêmico indique reprovação segue para análise do Conselho de Classe. O sistema registra o encaminhamento do estudante. Para cada disciplina encaminhada, o responsável registra se aguarda deliberação, se houve aprovação pelo conselho ou se a reprovação foi mantida. Mesmo quando o conselho aprova o estudante em Matemática e em História, cada disciplina recebe seu próprio registro. O resultado acadêmico que motivou o encaminhamento e a decisão do conselho ficam identificados separadamente.

O histórico escolar apresenta a situação final do estudante. Se ele avançar com dependência conforme o regime da escola, o histórico registra a progressão parcial e identifica as disciplinas em dependência. Na ata, o responsável informa quem decidiu sobre cada disciplina. Quando a aprovação decorre de votação, basta indicar se foi unânime ou por maioria. A aprovação é unânime quando todos os que votaram naquela disciplina foram favoráveis.

Para preparar a reunião, a coordenação reúne o perfil do aluno, relatórios, pendências, acompanhamentos, intervenções e pareceres docentes já registrados. A equipe consulta esses documentos e faz a análise qualitativa. O sistema auxilia na preparação da ata e vincula a deliberação de cada estudante à ata correspondente. O fluxo dispensa pontuação automática de pareceres ou um novo questionário de avaliação. O plano anterior descreve os [relatórios e pendências](projeto/02-requisitos-funcionais.md) e o [percurso de acompanhamento com pareceres e intervenções](projeto/04-areas-fluxos-e-responsabilidades.md).

O perfil pedagógico reúne a evolução do estudante ao longo dos anos em que frequentou a instituição. O percurso anterior em outras escolas tem como referência o histórico escolar oficial. Notas e frequência externas aproveitadas na transferência conservam sua origem identificada.

## 5. Avaliação qualitativa e assiduidade

- O tipo **avaliação qualitativa** fica fora da segunda chamada, inclusive quando há uma reposição única para todas as provas elegíveis. No painel previsto, o professor nomeia os critérios e cadastra as atividades. A LDB prevê a prevalência dos aspectos qualitativos sobre os quantitativos. O artigo não determina uma nota separada com esse nome. [LDB, art. 24, V, “a”](https://www.planalto.gov.br/ccivil_03/leis/l9394compilado.htm)
- A entrada será **em pontos**, inclusive decimais, na escala da escola. Cada valor representa pontos do total da qualitativa. A soma pode crescer durante o cadastro, respeitando o máximo, até completar a distribuição dos 10 ou 100 pontos.
- A coordenação pode definir prazo para cadastrar e ajustar a composição e uma quantidade mínima de **atividades**. O professor pode usar o mínimo ou acrescentar mais, distribuir pontos e editar dentro do prazo. Pode ampliar ou reduzir o número de critérios. Por exemplo, três atividades podem coexistir com participação e comportamento. A coordenação poderá consultar atividades, critérios e valores.
- Assiduidade é um critério opcional, com valor definido pelo professor. A sugestão de pontuação usa a frequência **nas aulas daquela disciplina no período**. O sistema calcula os pontos com a proporção exata de presenças e arredonda uma única vez ao preencher o campo, usando a precisão de lançamento da escola e o método metade para cima. Se o critério vale 1 ponto e houve 19 presenças em 20 aulas de Matemática, a sugestão é 0,95 com duas casas ou 1,0 com uma casa.
- O campo já vem preenchido. O professor pode manter a sugestão ou editar a pontuação, por exemplo para recompor parcial ou integralmente uma perda mediante atividade extra por falta justificada. Se a chamada for corrigida durante o período aberto e a pontuação ainda for automática, o sistema atualiza a pontuação pela frequência corrigida. Com o período fechado, a pontuação lançada fica preservada e qualquer alteração segue o fluxo de correção autorizado. Se a chamada for corrigida após a edição manual, o sistema mantém a pontuação lançada e apresenta a sugestão recalculada ao professor, que decide se deseja aplicá-la. A frequência real continua registrada. Valem as regras de prazo, bloqueio e histórico de edição.

## 6. Planejamento de aulas, diário e andamento por turma

- O professor organiza o planejamento por série, pode atribuí-lo ou copiá-lo para várias turmas e turnos e reaproveitá-lo de um ano para outro. **Cada turma tem andamento independente**, inclusive nas datas, no conteúdo trabalhado e nas conclusões. O planejamento pode ser impresso como documento da escola, inclusive para auditoria.
- Cada linha da tabela exige **data prevista** e **conteúdo previsto**. Os demais campos sugeridos são tema, competências específicas, habilidades, objetivos, recursos didáticos (inclusive livro, capítulo e páginas), metodologia, avaliação prevista e referências. Por padrão, são livres e opcionais. A escola pode definir obrigatoriedade. Competências e habilidades podem fazer referência à BNCC ou usar a descrição própria da escola.
- No lançamento da aula, o diário oferece planejamentos próximos da data em questão e permite buscar pelo tema um planejamento anterior. A linha escolhida preenche o registro com **texto copiável e editável** e deixa identificada sua origem. O professor pode complementar, remover trechos ou escrever diretamente no diário. A edição do relato preserva o planejamento de origem.
- A data prevista e a data efetiva podem divergir. Um mesmo planejamento pode preencher mais de uma aula. Indicações como “parte 1”, “parte 2” ou a observação sobre uma interrupção são opcionais. O diário registra o que aconteceu na aula, inclusive a chamada. O acompanhamento ajuda o professor a localizar o último registro, onde parou e o que pretendia trabalhar em seguida.
- O professor pode marcar um tema como concluído na turma, inclusive se escreveu as aulas diretamente no diário. O tema sai das pendências **apenas daquela turma**. Ao fim do bimestre, trimestre ou semestre, pode registrar como concluído o conjunto planejado daquele período para a turma. Essa ação pertence ao acompanhamento e preserva os registros do diário.
- Tema ainda por trabalhar pode seguir pendente para o próximo bimestre. Pedir aula extra à coordenação é opcional. Após retomar e concluir o tema, o professor encerra a pendência da turma. Uma comparação entre planejado e realizado ao fim do ano foi sugerida como auxílio, respeitando a flexibilidade de cada turma.

### Grade semanal de horários

A coordenação monta a grade manualmente, inclusive arrastando e reposicionando as aulas. O professor informa os dias e horários disponíveis e a coordenação valida essa disponibilidade. O sistema compara as aulas previstas e distribuídas na semana por disciplina, turma e professor e sinaliza pendências e excedentes.

**Conflitos.** Detectar automaticamente sobreposições de professor, turma, sala ou laboratório e alocações fora da disponibilidade validada. A escola pode configurar preferências sobre aulas consecutivas, distribuição semanal, quantidade diária por disciplina e intervalos entre aulas.

**Limites e distribuição semanal.** A escola pode fixar a carga máxima de cada professor por dia e por turno, somando as aulas de todas as turmas e disciplinas. Pode configurar como distribuir as aulas de cada disciplina ao longo da semana para evitar concentração em poucos dias.

**Disponibilidade.** O professor classifica cada horário como disponível, indisponível, preferencial ou disponível excepcionalmente. A coordenação valida a disponibilidade informada.

**Horários fixos e espaços.** A coordenação pode fixar aulas para que a reorganização automática preserve seus horários. A escola pode vincular aulas a laboratórios, quadras, auditórios e outros ambientes. O controle de disponibilidade identifica reservas simultâneas do mesmo espaço.

**Limite obrigatório por turma.** Impedir três horários letivos consecutivos do mesmo professor na mesma turma, mesmo que ele lecione disciplinas diferentes. Um intervalo previsto na grade ou uma aula ministrada por outro professor interrompe a sequência. Um horário vago na agenda do docente, por si só, não constitui intervalo oficial da turma.

**Preferência de distribuição diária.** Evitar ao máximo três ou mais aulas do mesmo professor na mesma turma no mesmo dia, inclusive em blocos separados. Se uma terceira aula for necessária, a distribuição ainda deve respeitar o limite de aulas consecutivas. Interromper uma sequência não zera o total diário.

**Preferência de continuidade para o professor.** Concentrar as aulas em blocos contíguos dentro da disponibilidade validada, inclusive alternando turmas. Evitar horários letivos vagos entre a primeira e a última aula do professor no dia. Admitir essas janelas somente em caso de extrema necessidade. O recreio previsto para o turno não é uma janela docente.

| Exemplo | Resultado esperado |
| --- | --- |
| Mesmo professor de Matemática no 8º A em três horários seguidos | Bloquear a terceira aula consecutiva. |
| Duas aulas de Matemática seguidas de Física com o mesmo professor na mesma turma, sem intervalo | Bloquear a terceira aula, mesmo com a mudança de disciplina. |
| Duas aulas de Matemática no 8º A, recreio e outra com o mesmo professor | Admitir se necessário e sinalizar a terceira aula do dia. |
| Duas aulas de Matemática no 8º A, História com outro professor e retorno à Matemática | A sequência foi interrompida. Ainda há três aulas do professor de Matemática nessa turma no dia. |
| Professor com cinco aulas na terça-feira em turmas diferentes | Preferir do 1º ao 5º ou do 2º ao 6º horário, conforme a disponibilidade. |
| Professor no 1º, 3º e 4º horários, com o 2º horário letivo livre | Identificar a janela e priorizar uma alternativa contínua, se viável. |

**Simulações.** Antes da publicação, a coordenação pode criar e comparar versões experimentais sem alterar a grade vigente. A comparação considera conflitos, janelas, distribuição de carga horária e atendimento às preferências.

**Painel de qualidade da grade.** Para cada versão, apresentar a quantidade de conflitos, as janelas por professor, os professores acima dos limites de carga, as aulas ainda não distribuídas, o percentual de atendimento às disponibilidades e os casos de concentração excessiva de disciplinas.

**Alterações e publicação.** Mudanças pontuais de horário, substituições e trocas de aulas preservam a grade permanente e o histórico. Conferir as regras na grade efetiva de cada data. Atualizar as versões publicadas para professores, alunos, responsáveis e gestão após alterações autorizadas, respeitando os vínculos de cada perfil.

**Evolução futura.** A geração automática deverá respeitar os limites obrigatórios, buscar a melhor distribuição entre as alternativas viáveis e permitir ajustes manuais. Evitar janelas do professor não justifica criar uma sequência proibida na turma.

#### Gestão operacional da grade

- **Disponibilidade excepcional.** Usar um horário marcado como disponível excepcionalmente exige confirmação do professor ou autorização registrada pela coordenação.
- **Rascunho e publicação.** A coordenação pode salvar um rascunho com conflitos. Enquanto houver incompatibilidade com uma regra obrigatória, o sistema impede a publicação. Preferências de distribuição geram avisos.
- **Trocas.** O professor pode solicitar uma troca de aulas com outro docente. A mudança exige a confirmação dos professores envolvidos e a aprovação da coordenação.
- **Ausências.** Ao registrar uma ausência prevista ou imprevista de professor, o sistema identifica automaticamente as aulas afetadas para que a coordenação organize as substituições.
- **Atividades extraclasse.** A escola pode reservar horários para reuniões pedagógicas, planejamento, atendimento às famílias, formação continuada e outras atividades institucionais.
- **Impressão e exportação.** Os perfis autorizados podem imprimir grades ou exportá-las em PDF e Excel por professor, turma, sala, turno, segmento ou escola.
- **Histórico.** Cada grade publicada tem identificador de versão, data de vigência e responsável. As versões anteriores permanecem disponíveis para consulta e auditoria.

#### Banco de aulas para reposição

O banco reúne aulas previstas e não ministradas, com o motivo e a carga horária pendente. A coordenação pode reagendar as reposições. A ausência do titular por si só não gera débito de carga horária. Quando o substituto ministra integralmente a aula prevista, o sistema considera a carga cumprida e registra quem efetivamente ministrou a aula. Se a aula ocorreu e falta lançar a chamada, a pendência é de frequência.

**Apuração em minutos.** O sistema contabiliza a carga prevista, ministrada e pendente em minutos e permite visualizá-la em horas e em horas-aula, conforme a duração definida na grade.

**Reposição parcial e baixa automática.** A coordenação pode autorizar a divisão de uma reposição entre vários encontros. Ao registrar no diário uma aula ministrada vinculada à reposição, o sistema abate automaticamente os minutos efetivamente repostos. O agendamento por si só não reduz o saldo. Para uma pendência de 50 minutos reposta em dois encontros de 25 minutos, restam 25 minutos após o primeiro registro e zero após o segundo.

**Reposição coletiva.** A coordenação pode organizar dias de reposição com várias turmas, disciplinas e professores, inclusive em sábados letivos. Cada aula contribui com sua duração. Para cada turma, a mesma data conta uma única vez na apuração dos dias letivos.

**Suspensões institucionais.** A escola pode registrar em lote a suspensão de aulas por eventos, feriados extraordinários, problemas estruturais ou outros motivos. O sistema identifica as aulas atingidas e a carga horária afetada, preservando o motivo e a previsão original.

**Comunicação de alterações.** Conforme a configuração da escola, mudanças na grade publicada podem gerar avisos automáticos aos professores, alunos e responsáveis afetados.

#### Painel de carga horária

A gestão acompanha a carga prevista e realizada, o percentual de cumprimento, o saldo pendente por disciplina, professor e turma e as reposições agendadas. O painel distingue o que já foi ministrado da projeção até o encerramento do ano letivo e destaca o risco de não cumprir a carga prevista.

### Projetos pedagógicos e atividades complementares

**Cadastro e acompanhamento.** A escola registra objetivos, responsáveis, cronograma, disciplinas, turmas participantes e resultados esperados. Professores de várias disciplinas, turmas e segmentos podem acompanhar um mesmo projeto interdisciplinar de forma compartilhada, conforme suas permissões.

**Eventos e calendário.** A escola pode cadastrar feiras de ciências, olimpíadas, gincanas, semanas culturais, palestras e outros eventos no calendário escolar. A divulgação segue as regras de publicação da agenda da escola.

**Carga horária e frequência.** A coordenação define, conforme as regras aplicáveis, se a atividade integra a carga horária letiva e quais disciplinas serão contempladas. O tempo da atividade conta uma única vez no total de cada turma, mesmo que envolva várias disciplinas ou substitua aulas da grade. A equipe pode fazer chamada específica para eventos, projetos, aulas de campo e atividades externas.

**Autorizações.** A escola pode solicitar pelo portal a autorização dos responsáveis para excursões, visitas técnicas e outras atividades externas. O sistema preserva o histórico das confirmações. A autorização para participar e a presença efetiva são registros distintos.

**Avaliação.** O professor pode utilizar a participação ou o desempenho em um projeto como componente de uma avaliação, respeitando os critérios e a composição definidos pela escola.

**Relatório de execução.** A equipe registra os participantes, os resultados alcançados, as dificuldades, as observações e a avaliação final do projeto.

**Certificados e declarações.** A escola pode emitir certificados de participação e declarações de carga horária com modelos personalizáveis e verificação de autenticidade.

#### Organização de eventos escolares

**Participação.** A escola define se a atividade é obrigatória, facultativa ou destinada a grupos específicos de estudantes.

**Inscrições.** Alunos e responsáveis podem se inscrever pelo portal. A escola configura o período de inscrição e o limite de participantes e acompanha confirmações e lista de espera.

**Autorizações.** O painel distingue autorizações pendentes, concedidas, recusadas e vencidas. A equipe pode registrar também as recebidas presencialmente, preservando o histórico.

**Atividades alternativas.** A coordenação pode cadastrar uma alternativa para quem não participar do evento e acompanhar a frequência, a entrega e a avaliação dessa atividade.

**Equipes.** A escola designa professores e funcionários responsáveis por grupos de alunos, atividades, ambientes e horários durante o evento.

**Recursos e infraestrutura.** A equipe organiza as reservas de espaços, equipamentos, materiais e transporte. O sistema identifica conflitos de utilização.

**Custos.** A escola pode registrar valores de participação e a situação de pagamento ou isenção por participante. A integração com o módulo financeiro fica para uma etapa futura.

**Painel de eventos.** A equipe acompanha participantes previstos e confirmados, vagas restantes, lista de espera, autorizações pendentes, responsáveis, recursos necessários e outras pendências organizacionais. A confirmação da inscrição, a autorização, a situação financeira e a presença efetiva são informações distintas, consultadas conforme as permissões de cada perfil.

**Reaproveitamento.** A escola pode copiar a estrutura de planejamento de eventos de anos anteriores e ajustá-la para uma nova edição. Inscrições, autorizações e pagamentos permanecem vinculados à edição de origem e não são copiados.

#### Gestão e encerramento de eventos

- **Alterações e cancelamentos.** A escola pode reagendar o evento, alterar o local ou cancelar a realização. Registra a justificativa, preserva o histórico e comunica os envolvidos.
- **Desistências.** Alunos e responsáveis podem registrar desistência pelo portal dentro do prazo configurado pela escola. A desistência libera a vaga e permite convocar o próximo candidato da lista de espera.
- **Renovação das autorizações.** Se houver mudança significativa de data, local ou condições de participação, a escola pode exigir nova autorização dos responsáveis.
- **Presença.** A equipe pode realizar a chamada manualmente, de forma individual ou coletiva. A identificação pelo QR Code da carteirinha é uma evolução futura.
- **Certificação.** A escola define os critérios para emitir certificados, como frequência mínima, participação nas atividades e entrega de trabalhos.
- **Avaliação do evento.** A escola pode oferecer pesquisas opcionais de satisfação a alunos, responsáveis e funcionários. A gestão consulta os resultados consolidados.
- **Calendário institucional.** Os usuários podem consultar os eventos publicados para seu perfil nas visões diária, semanal, mensal e anual, com filtros por público, segmento, turma e categoria. A divulgação segue as regras da agenda escolar da seção 2.
- **Arquivo institucional.** A escola preserva o histórico dos eventos realizados, incluindo participantes, relatórios, documentos e resultados, conforme as regras de acesso e retenção.

### Gestão e acompanhamento dos professores

**Perfil profissional.** O cadastro reúne formação acadêmica, habilitações, especializações, experiências, disciplinas que o professor pode ministrar e documentos profissionais.

**Histórico institucional.** A escola preserva os períodos de atuação, as funções exercidas, as turmas, as disciplinas, a carga horária e as substituições do professor na instituição.

**Observação de aulas.** A coordenação pode usar fichas personalizáveis para registrar visitas pedagógicas, observações, pontos positivos e oportunidades de melhoria.

**Devolutivas pedagógicas.** A coordenação registra as orientações compartilhadas com o professor. Ele pode confirmar ciência e acrescentar comentários à devolutiva.

**Formação continuada.** A escola registra cursos, capacitações, oficinas e reuniões formativas, com participantes, carga horária e certificados.

**Plano de desenvolvimento profissional.** A escola pode estabelecer objetivos individuais, ações de melhoria e prazos e acompanhar a evolução do professor.

**Painel de acompanhamento docente.** A gestão consulta os indicadores do grupo 4 do catálogo desta seção. O acompanhamento do planejamento considera o andamento de cada turma e as mudanças no calendário. Os indicadores apoiam a análise da equipe e não geram classificações nem penalidades profissionais automáticas.

**Confidencialidade.** O acesso às observações profissionais, às devolutivas e aos planos individuais é restrito aos profissionais autorizados. O sistema preserva o histórico de alterações. A consulta ao painel, por si só, não concede acesso a esses registros.

**Avaliação institucional dos professores.** A escola pode habilitar a avaliação pela coordenação, a autoavaliação docente e as pesquisas com alunos e responsáveis. A instituição define os critérios de avaliação.

### Reuniões pedagógicas e alinhamento da equipe

A escola decide se utiliza o registro de reuniões e configura seu uso. O Conselho de Classe mantém o fluxo próprio da seção 4.

- **Agendamento.** A coordenação pode marcar reuniões individuais, coletivas, extraordinárias ou recorrentes. A agenda alerta sobre conflitos de horário.
- **Pauta.** A coordenação organiza os assuntos e pode abrir a pauta para sugestões dos participantes.
- **Participação.** O registro distingue convidados, presentes e ausentes e permite informar justificativas de ausência.
- **Ata.** A equipe pode editar a ata simplificada até a validação. O sistema mantém o histórico de alterações e permite imprimir a ata.
- **Encaminhamentos.** Cada decisão pode gerar uma tarefa com responsável e prazo opcional. A coordenação acompanha a execução pelo painel.
- **Continuidade.** Na reunião seguinte da equipe, o sistema apresenta automaticamente os encaminhamentos anteriores ainda pendentes.
- **Sigilo.** A escola seleciona quem pode consultar a ata e as decisões e pode solicitar ciência aos participantes. A consulta respeita as permissões de acesso.
- **Histórico.** A equipe autorizada pode pesquisar as reuniões por período, assunto, participante, turma e tipo de reunião.

### Professor substituto

A coordenação cadastra a substituição temporária, identifica o professor titular e o substituto e define a disciplina, as turmas e as datas de início e término. Para esse período e essas turmas, a coordenação escolhe quais lançamentos o substituto pode fazer na disciplina entre aulas, frequência, tarefas e notas.

Durante a substituição, o professor substituto pode consultar o planejamento do titular e acompanhar o andamento de cada turma sob sua responsabilidade na disciplina. Com permissão para lançar aulas, pode reaproveitar e editar o texto no diário para registrar o conteúdo ministrado. Pode marcar temas como concluídos apenas na turma em que os concluiu. A edição do relato e a conclusão de temas preservam o planejamento original, que o substituto só pode alterar com autorização da coordenação.

Ao término do período, o sistema encerra automaticamente o acesso concedido pela substituição e preserva a autoria de todos os registros.

Ao retornar, o professor titular pode consultar os registros do substituto e corrigi-los enquanto o período de lançamentos estiver aberto. Se o período estiver encerrado, o titular deve solicitar a correção à coordenação. O sistema preserva a autoria original e registra no histórico quem fez cada alteração e quando.

### Aulas previstas e regularização da chamada

A coordenação programa as aulas do ano por professor e turma e define os prazos de lançamento. O diário permite comparar as aulas previstas com o que ocorreu.

- **Aula não realizada por mudança no calendário.** O professor identifica a aula prevista e registra o motivo. O sistema preserva a previsão no histórico e dispensa a chamada daquela aula.
- **Aula ministrada com chamada pendente.** Se a frequência ainda não tiver sido lançada no dia da aula, o sistema avisa quem responde pela chamada. Quando a atribuição é docente, o professor recebe o aviso. A coordenação acompanha a pendência até o lançamento. O aviso é um lembrete enquanto o prazo estiver aberto. A chamada fica em atraso após o vencimento.
- **Lançamento posterior em lote.** O professor pode usar registros manuais e lançar aulas, frequências sob sua responsabilidade e notas de uma só vez dentro dos prazos definidos pela coordenação. Cada chamada conserva a data da aula, a turma, a disciplina e o horário. O histórico registra quem efetuou o lançamento e quando. A frequência depende do registro efetivo da chamada.

### Registros / Frequência — fluxo proposto

1. No planejamento, a coordenação define quem fará a chamada: professor, secretário ou auxiliar de secretaria. O lançamento da frequência fica disponível para a função atribuída. Quando a atribuição for do professor, a lista aparece logo abaixo do registro das aulas.
2. No planejamento anual, a escola escolhe as ofertas e configura a grade por etapa, modalidade, turno e turma: dias da semana, quantidade e ordem dos horários, início, término, duração, intervalos e distribuição das aulas. Para oferta cadastrada como Ensino Fundamental ou Médio, o sistema confere os mínimos correspondentes à etapa e modalidade. Quando houver insuficiência, o alerta é obrigatório para a coordenação e fica visível à direção na anuência. A direção pode confirmar o planejamento; a pendência continua associada à versão da grade. Outros perfis, como curso livre, curso técnico independente ou ensino superior, não herdam esses parâmetros.
3. O professor escolhe série, turma e data no calendário e seleciona os horários em que lecionou aquela disciplina. Um registro diário pode abranger o 1º e o 2º horários, ou o 1º e o 4º. O professor pode aproveitar o planejamento e editar o conteúdo ministrado. O lançamento abrange os horários selecionados naquela turma e disciplina.
4. A frequência continua individual por horário. Quem faz a chamada marca apenas os ausentes. O professor responsável pode indicar opcionalmente **Falta justificada**, **Falta com atestado** ou **Outros** junto à falta de cada aluno. A coordenação acompanha as justificativas pendentes, analisa cada caso, responde e pode registrar a justificativa diretamente na falta correspondente. Os comprovantes, inclusive atestados, ficam restritos à coordenação. A escola escolhe se informa o professor. Quando optar por informá-lo, a secretaria pode comunicar a decisão ou o professor pode consultar no diário uma indicação breve, como “Falta justificada — motivo médico”. A coordenação pode deixar uma mensagem opcional ao professor vinculada àquela falta. Ao registrar a chamada, os alunos sem marca de falta naquele horário contam como presentes. Se todos compareceram, a chamada pode ser registrada sem faltas. A simples abertura da lista não atesta presença.

   Quando o comprovante abrange várias aulas, a coordenação registra uma única justificativa para o aluno, com início e fim do período coberto. Um atestado de três dias justifica as faltas do aluno nas aulas desses três dias, inclusive as lançadas depois. A frequência segue a chamada de cada aula: presenças permanecem presenças e aulas com chamada pendente aguardam o registro.
5. Ao fim do turno, a coordenação avalia as ocorrências de frequência no relatório pedagógico, inclusive quando a chamada é feita pelos professores. O relatório reúne turma, aluno, data, horários e marcações. Por exemplo, se em seis aulas da manhã há duas presenças seguidas de quatro faltas registradas, o caso deve aparecer para apuração de possível saída antecipada, mesmo que cada professor tenha registrado corretamente a sua aula. A coordenação verifica o que ocorreu. As marcações originais permanecem até que haja motivo para corrigi-las. Uma chamada ainda por fazer continua pendente e não conta como falta.

6. Se a apuração confirmar uma saída autorizada, a coordenação registra o ocorrido e o motivo e encerra a verificação. Quando a secretaria já lança a ocorrência validada, a escola decide se exige conferência adicional. Em ambos os percursos, as faltas nas aulas que o aluno deixou de frequentar permanecem no diário.

A coordenação define a duração habitual da hora-aula por etapa e configura o início e o término de cada horário e os intervalos na grade da turma. No diário, o professor vê o formato e a duração já preenchidos para a disciplina e a turma. Por exemplo, basta marcar **1º horário (7h às 7h50)** e **2º horário (7h50 às 8h40)** para registrar as duas aulas. Se uma delas ocorrer de forma diferente, o professor pode ajustar o registro daquela aula. A grade da turma e os demais horários conservam os valores previstos.

Para o fundamental e o médio, a LDB atribui o controle de frequência à escola, observadas as normas do sistema de ensino e o regimento. A coordenação configura a atribuição operacional conforme essas disposições. [LDB, art. 24, VI](https://www.planalto.gov.br/ccivil_03/leis/l9394compilado.htm)

Sugestão de interface a validar: tabela com uma linha por aluno e uma coluna de faltas para cada horário selecionado. Assim, no mesmo lançamento diário, uma falta no 4º horário pode ser registrada independentemente da presença no 1º.

### Tarefas vinculadas à aula

Durante o registro da aula, o professor pode indicar uma tarefa para a turma. O diário associa a tarefa à aula, à disciplina e à turma.

Por padrão, os pais e responsáveis vinculados ao aluno podem consultar as tarefas no perfil dele. A escola pode personalizar as informações exibidas ou desabilitar essa consulta. A visualização padrão inclui descrição e orientações, disciplina, professor, data de entrega quando definida e observações destinadas à família. A situação da entrega aparece quando o professor ativa o controle individual daquela tarefa.

A coordenação escolhe os canais e os eventos que geram avisos automáticos de tarefas às famílias. O portal do aluno e dos responsáveis vem habilitado por padrão. O e-mail é opcional e o WhatsApp está previsto como integração futura e opcional. A escola pode ativar avisos de nova tarefa, de aproximação do prazo quando houver data de entrega e de tarefa marcada como “Não entregue” quando houver controle individual.

Ao cadastrar a tarefa, o professor escolhe como acompanhá-la.

- **Apenas orientação (padrão).** A tarefa fica disponível para consulta sem gerar pendências de entrega.
- **Atividade acompanhada.** O professor marca na lista da turma quem entregou a atividade.
- **Atividade pontuada.** O professor acompanha as entregas e define quantos pontos a tarefa vale na avaliação qualitativa da disciplina e do período. O mesmo cadastro alimenta o diário e a composição da nota. A atividade conta uma única vez, respeitando os limites de pontos e os prazos da seção 5.

Para cada atividade pontuada, o professor escolhe como atribuir os pontos.

- **Automática por entrega.** Ao marcar a entrega de um aluno, o sistema atribui a ele o valor integral da atividade.
- **Individual.** O professor avalia a qualidade do trabalho e informa a pontuação de cada aluno até o valor máximo da atividade.

Nos dois modos, o professor pode editar os pontos dentro do período autorizado, respeitando o máximo da atividade. O histórico registra o valor anterior, o novo valor, a autoria e a data da alteração.

Nas tarefas com controle individual, o sistema registra a data efetiva da entrega e apresenta a situação de cada aluno como **Pendente**, **Entregue**, **Entregue em atraso**, **Não entregue** ou **Dispensado**.

Quando vence o prazo de uma tarefa com controle individual, o sistema altera automaticamente apenas os registros **Pendentes** para **Não entregue**. O vencimento não atribui zero nem altera a pontuação. O professor pode dispensar o aluno, registrar uma entrega tardia ou definir a pontuação da atividade dentro do período autorizado.

Em caso de **dispensa justificada de atividade pontuada**, o professor escolhe uma das opções permitidas pela escola para o aluno dispensado.

- Conceder a pontuação integral da atividade.
- Solicitar uma atividade substitutiva de mesmo valor.
- Redistribuir proporcionalmente o valor da atividade dispensada entre as demais atividades que compõem a nota qualitativa do aluno naquela disciplina e período.

O professor decide se aceita a entrega após o prazo da tarefa, respeitando o período de lançamento definido pela coordenação. Se a atividade valer pontos, pode conceder o valor integral ou parcial. Quando a pontuação for automática, o professor pode ajustar o valor atribuído à entrega aceita, com registro no histórico.

### Painel de tarefas do professor

Na turma selecionada, o professor vê uma linha por atividade com controle individual e os totais por situação de entrega. Cada aluno conta uma vez por atividade, conforme sua situação atual. As colunas distinguem **Entregue**, **Entregue em atraso**, **Pendente**, **Não entregue** e **Dispensado**.

Ao selecionar um total, o professor vê os alunos daquela atividade e situação. Pode atualizar as entregas e, nas atividades pontuadas, os pontos, respeitando as permissões e o período de lançamento. Os totais refletem as alterações.

O professor também pode consultar o histórico individual de tarefas do aluno para acompanhar sua evolução e subsidiar reuniões com responsáveis e o Conselho de Classe.

### Central de Comunicações da Escola

A central é um módulo compartilhado por toda a plataforma, com configuração própria e histórico das comunicações. Reúne comunicados gerais e mensagens sobre tarefas, avaliações, reuniões, ocorrências, boletins e pendências.

A coordenação define as permissões de envio de cada funcionário. Dentro do alcance autorizado, o remetente pode selecionar a escola inteira, um segmento, uma turma ou destinatários individuais. Os avisos automáticos seguem os canais e eventos configurados para cada finalidade.

A escola escolhe em cada comunicado se deseja solicitar confirmação de ciência. A central registra **Enviado** quando a mensagem é enviada e **Visualizado** quando registra que o destinatário a abriu. Nos comunicados com solicitação de ciência, a situação passa a **Ciência confirmada** somente quando o responsável confirma expressamente. O histórico identifica o responsável que confirmou, a data e a hora da confirmação.

### Orientações e procedimentos institucionais

Na Central de Comunicações, a direção e os profissionais autorizados podem cadastrar normas, procedimentos e instruções. A escola organiza o acervo por categorias pedagógicas, administrativas, disciplinares, operacionais ou outras que definir.

- **Destinatários.** Quem publica seleciona setores, funções, segmentos, equipes ou profissionais específicos, respeitando suas permissões de envio.
- **Vigência e versões.** Cada orientação tem data de início e pode ter data de término. A biblioteca preserva as versões anteriores e destaca a vigente.
- **Ciência e pendências.** A escola pode exigir confirmação de leitura. A simples visualização mantém a pendência no painel até que o destinatário confirme expressamente a ciência. O histórico identifica o profissional, a versão recebida, a data e a hora da confirmação. O painel mostra aos gestores autorizados quem ainda precisa confirmar.
- **Consulta e materiais.** Cada profissional pode pesquisar a qualquer momento as orientações vigentes a que tem acesso. A equipe pode vincular arquivos, formulários, modelos, roteiros e listas de verificação, inclusive materiais do [Guia de Apoio à Gestão Pedagógica](guia-apoio-pedagogico.md).
- **Evolução futura.** Um assistente de IA poderá responder a consultas com base nas orientações oficiais vigentes da própria instituição, respeitando as permissões de quem consulta.

### Revisão de procedimentos e melhoria contínua

A escola pode habilitar a revisão de procedimentos diante de situações recorrentes ou casos complexos. Os indicadores aproveitam os registros existentes para mostrar recorrências por turma, segmento, período ou categoria.

- **Proposta e análise.** Profissionais autorizados podem sugerir a revisão de um procedimento. A coordenação analisa a situação e decide se é necessário mudar a prática institucional.
- **Plano de ação.** A coordenação pode definir ações preventivas ou corretivas, responsáveis e prazos. Quando a revisão resultar em mudança de orientação, a equipe pode vinculá-la à versão correspondente nas [orientações institucionais](#orientações-e-procedimentos-institucionais).
- **Resultados e memória institucional.** A equipe pode comparar indicadores anteriores e posteriores à intervenção e registrar as soluções adotadas e os resultados observados para consulta futura.
- **Confidencialidade.** As orientações gerais preservam a identidade dos envolvidos e excluem relatos individuais e detalhes que permitam identificá-los.
- **Evolução futura.** Um assistente de IA poderá identificar padrões e sugerir encaminhamentos. Toda sugestão dependerá de avaliação humana antes de qualquer ação.

### Passagem de turno e continuidade das atividades

A escola pode habilitar ou desabilitar o livro digital de passagem de turno. Quando habilitado, o livro reúne as informações relevantes para a equipe seguinte e apresenta automaticamente as pendências abertas que ela está autorizada a consultar. Uma pendência que atravessa vários turnos mantém o mesmo registro e histórico.

- **Encaminhamento.** A equipe pode atribuir a pendência a um profissional ou setor e indicar a prioridade (normal, atenção, urgente ou crítica).
- **Ciência e continuidade.** A escola pode exigir confirmação de recebimento. Quem assume o atendimento pode complementar o registro e informar as providências tomadas. A ciência, por si só, mantém a pendência aberta.
- **Encerramento.** O histórico registra a resolução, a justificativa, o responsável pelo encerramento, a data e o horário.
- **Painel e sigilo.** A direção e a coordenação acompanham as pendências por turno, setor, responsável e prioridade. A vice-direção consulta os turnos sob sua responsabilidade conforme a delegação recebida. O livro e o painel preservam o sigilo dos registros de origem. Somente profissionais autorizados consultam informações sensíveis.

### Painel diário da coordenação

Cada coordenador começa com um painel padrão e pode escolher, entre os indicadores autorizados pela escola, quais exibir, onde posicioná-los e em que ordem de prioridade. As preferências valem apenas para o próprio painel. Por exemplo, a coordenação pedagógica pode destacar desempenho e avaliações, enquanto a disciplinar pode priorizar frequência e ocorrências.

No planejamento, a escola define quais alertas considera críticos. Enquanto estiverem ativos, esses alertas permanecem visíveis no painel dos responsáveis, mesmo que eles ocultem o indicador correspondente. Por exemplo, quem acompanha o fechamento continua vendo o aviso de uma chamada pendente que impede o encerramento, mesmo que tenha ocultado o indicador de frequência.

A coordenação acompanha a rotina escolar em um painel com visão geral e acesso aos detalhes. Pode consultar uma etapa inteira, como o Ensino Médio, uma categoria de turmas ou uma disciplina. O desenho deve acomodar outros agrupamentos, como um curso em uma futura oferta de ensino superior.

A frequência é um dos indicadores do painel. A coordenação configura os limites de alerta preventivo. O painel apresenta os alunos com **frequência regular**, **em risco** e **abaixo do mínimo exigido**. A consulta por disciplina ajuda a localizar onde as faltas se concentram. O efeito no resultado acadêmico depende da regra aplicável à oferta.

Por exemplo, ao selecionar “Em risco” no Ensino Médio, a coordenação vê os casos por turma. Ao abrir uma turma, identifica os alunos que precisam de acompanhamento. Ao selecionar um aluno, pode consultar as disciplinas, as datas e os horários das faltas que explicam o alerta. Uma chamada ainda pendente aparece como pendência de registro.

### Indicadores dos relatórios pedagógicos

Os relatórios alimentam o painel da coordenação e apoiam o Conselho de Classe. O conjunto inicial aprovado inclui os seguintes indicadores e comparações.

- Médias por aluno, turma e disciplina.
- Percentual de alunos abaixo da média de aprovação.
- Evolução do desempenho entre períodos.
- Frequência e risco de reprovação.
- Pendências de avaliações e de recuperação.
- Comparação de desempenho entre turmas.

#### Catálogo complementar aprovado (16/12/2026)

Os oito grupos complementam os seis indicadores iniciais. A escola escolhe quais utilizar e cada coordenador personaliza seu painel. Os percentuais e prazos apresentados como exemplos são configuráveis e não estabelecem valores obrigatórios.

| Grupo | Indicadores aprovados e cuidados de leitura |
| --- | --- |
| 1. Desempenho acadêmico | Distribuição por faixa, mediana, dispersão, dificuldades em várias disciplinas, tendência de rendimento e pontos necessários para aprovação. Calcular aprovação direta entre os resultados concluídos, identificando quem passou sem recuperação. Sinalizar avaliações com concentração de resultados abaixo da referência do instrumento (por exemplo, acima de 60% ou 70% dos avaliados, conforme configuração). Ao ultrapassar o limite configurado, solicitar análise pedagógica do conteúdo, do instrumento e do contexto, sem atribuir responsabilidade automaticamente ao professor. |
| 2. Recuperações | Encaminhamento, comparecimento entre convocados com oportunidade realizada, melhora entre participantes com notas comparáveis, ganho médio, reincidência e aprovação após prova final ou Conselho. Separar ausência, reagendamento e resultado pendente. |
| 3. Frequência e engajamento | Faltas consecutivas ou concentradas por disciplina, dia ou horário, atrasos, saídas antecipadas, entregas e relação entre frequência e desempenho. Medir a parcela do limite de faltas já utilizada. Quando houver data de prova, cruzar com a chamada dos horários correspondentes e o registro de não comparecimento. Uma ausência no mesmo dia não prova que o aluno perdeu a avaliação. |
| 4. Acompanhamento docente | Aulas e carga horária previstas e realizadas, temas concluídos por turma, prazos de entrega das avaliações e pendências de notas e chamadas. Acompanhar o cumprimento do planejamento, a regularidade dos registros, a pontualidade nas entregas, a participação em formações, as pendências administrativas e pedagógicas e a evolução dos indicadores acadêmicos das turmas. Considerar alterações de calendário e quem responde pela chamada. |
| 5. Acompanhamento individual | Evolução, ocorrências recorrentes, reincidência em grupos de risco, intervenções, atendimentos, encaminhamentos abertos e resultados posteriores. Acompanhar os [encaminhamentos externos](#encaminhamentos-externos-e-devolutivas) pendentes, concluídos e sem devolutiva. Acompanhar os [retornos às famílias](#retorno-à-família-após-atendimento) e seu tempo médio em indicador próprio. Medir o tempo médio do alerta ao primeiro atendimento ou encaminhamento registrado, exibindo também casos sem resposta e tempo em aberto. Apurar convocações atendidas por ao menos um responsável entre as já realizadas, excluindo cancelamentos. |
| 6. Gestão institucional | Aprovação, reprovação, dependência, abandono, transferências, evolução anual e metas do PPP. Comparar pedidos de transferência e transferências efetivadas por faixa de desempenho recente, usando como base os alunos da respectiva faixa. Manter abandono em separado e apurar motivos diretamente com a família. |
| 7. Qualidade dos registros | Diários completos, notas em branco, avaliações pendentes, inconsistências de frequência, justificativas pendentes e registros no prazo. |
| 8. Inclusão e Atendimento Educacional Especializado (AEE) | Percentuais de alunos com [Plano Educacional Individualizado (PEI)](#plano-educacional-individualizado-pei) vigente e com adaptações vigentes, separando os dois indicadores. Em etapa posterior ao [registro inicial do AEE](#aee-e-orientações-aos-professores), comparar os atendimentos registrados com os previstos no período. Acompanhar metas individuais do PEI junto aos indicadores gerais, com detalhes restritos à equipe autorizada e cuidado com grupos pequenos que permitam identificação. |

**Comparações.** Mostrar a quantidade de casos e a base do cálculo. Separar resultados pendentes de resultados abaixo da referência. Comparar turmas em períodos e escalas equivalentes.

**Frequência.** No Fundamental e no Médio, a referência de 75% de presença corresponde a 25% de faltas sobre o total de horas letivas. Usar 75% dessa margem equivale a 18,75% de ausências, exemplo de alerta interno adicional. A notificação ao Conselho Tutelar já é exigida quando as faltas ultrapassam 30% da margem permitida, ou seja, mais de 7,5% do total de horas nesse cenário. Conferir o fluxo institucional no [cruzamento com o PPP](ppp-cruzamento-e-horarios.md) e a [LDB, arts. 12, VIII, a, e 24, VI](https://www.planalto.gov.br/ccivil_03/leis/l9394.htm).

#### Grupos de acompanhamento pedagógico

A coordenação pode usar grupos em relatórios, filtros, painéis e intervenções pedagógicas.

- **Grupos manuais.** A coordenação seleciona os alunos que deseja acompanhar.
- **Grupos dinâmicos.** O sistema atualiza automaticamente os integrantes conforme os critérios configurados pela escola. Por exemplo, a escola pode reunir alunos com três ou mais disciplinas abaixo da média.

Quando o aluno deixa de atender aos critérios, pode sair automaticamente do grupo dinâmico. O sistema preserva o histórico de participação e a coordenação pode manter o acompanhamento manual.

Quando o aluno sai automaticamente de um grupo de risco, as intervenções em andamento permanecem ativas. Se a saída decorrer de melhora nos indicadores, o sistema sinaliza essa melhora à coordenação. O profissional responsável avalia a evolução do aluno e decide se mantém, reformula ou encerra cada intervenção. O registro da decisão respeita as permissões da escola. O sistema preserva todo o histórico de participação, intervenções e decisões.

Se o aluno voltar a atender aos critérios de risco do mesmo grupo dinâmico após ter saído, o sistema o reinclui automaticamente e alerta a coordenação sobre a reincidência. A equipe autorizada consulta o histórico e decide se dá continuidade a uma intervenção ativa, retoma uma anterior ou inicia uma nova. O retorno ao grupo, por si só, não cria nem reabre intervenções. A escola pode incluir a reincidência como indicador nos relatórios pedagógicos.

#### Painel de atenção pedagógica

Todo alerta começa aguardando análise. Ao registrar uma intervenção, o caso passa a **Em acompanhamento**. No vencimento do prazo, o sistema solicita reavaliação. Quando o problema é solucionado, a equipe encerra o alerta e o sistema preserva o histórico. Para alertas de atrasos recorrentes, aplica-se também a regra de recálculo por justificativa posterior descrita nesta seção. A prioridade do alerta é independente da situação do acompanhamento.

O aluno pode participar de vários grupos de risco ao mesmo tempo. O perfil do aluno reúne os indicadores desses grupos e evita repetir alertas sobre o mesmo fato. A escola configura quais combinações de fatores elevam a prioridade do acompanhamento. A coordenação pode ajustar essa prioridade manualmente mediante justificativa. O histórico registra a alteração, o responsável, a data e a justificativa. A consolidação e os ajustes de prioridade preservam a visibilidade dos alertas críticos ativos.

- Combinar sinais de frequência, desempenho e pendências nos níveis Atenção, Prioritário e Crítico. O alerta orienta a análise humana e não determina o resultado do aluno.
- Após uma intervenção registrada, permitir que a coordenação reduza o destaque de um aviso não crítico até a data de revisão (por exemplo, 15 dias). Manter o caso em acompanhamento e voltar a destacá-lo na revisão se continuar aberto.
- Elevar Atenção para Prioritário após o prazo configurado pela escola sem intervenção registrada. Preservar a data inicial e o histórico da mudança.
- Manter alertas críticos ativos sempre visíveis, conforme a regra já aprovada. Nenhuma pausa ou espera por escalonamento adia obrigações de comunicação.

#### Plano de Intervenção Pedagógica

No perfil do aluno, a equipe pode vincular uma única intervenção a vários alertas desse aluno, tanto no registro simplificado quanto no plano completo. A equipe avalia cada alerta conforme a evolução do aluno. Quando uma questão é resolvida, a equipe encerra o alerta correspondente sem alterar a situação dos demais. O histórico de cada alerta preserva o vínculo com a intervenção.

- **Registro simplificado (padrão).** É suficiente para uma observação, orientação ou atendimento pontual.
- **Plano de intervenção completo.** Destina-se ao acompanhamento continuado. Pode incluir, por exemplo, a dificuldade identificada, as metas, a ação proposta, o profissional responsável, o prazo de acompanhamento, o resultado observado e a situação da intervenção.

A escola pode configurar situações em que o plano completo é obrigatório. A coordenação também pode exigi-lo ao analisar um caso individual.

O registro integra o acompanhamento individual e pode subsidiar reuniões pedagógicas, atendimentos às famílias e o Conselho de Classe. O histórico permite consultar a ação realizada e o resultado observado na reavaliação.

##### Intervenções pedagógicas coletivas

A equipe pode planejar e registrar uma única intervenção para vários alunos, grupos ou turmas. Por exemplo, uma oficina de recuperação de Matemática pode reunir estudantes de turmas diferentes.

A coordenação escolhe como compor a lista de participantes de cada intervenção.

- **Grupo fixo (padrão).** A lista inicial é mantida até que a coordenação inclua ou retire participantes manualmente.
- **Grupo dinâmico.** Novos alunos que atendam aos critérios definidos podem ser incluídos automaticamente na intervenção em andamento.

Nos dois formatos, a saída de um participante preserva seu histórico. A saída do grupo de risco mantém a regra de continuidade das intervenções já iniciadas.

A equipe acompanha separadamente a participação, a evolução e os resultados de cada estudante. O histórico individual mantém o vínculo com a ação coletiva e os registros referentes ao próprio aluno, respeitando as permissões de acesso. A equipe avalia e encerra os alertas de cada aluno de forma independente.

##### Permissões de intervenção pedagógica

A escola pode personalizar as permissões abaixo, preservando a confidencialidade das informações e o histórico das alterações.

| Perfil | Permissões padrão |
| --- | --- |
| Direção | Consultar e acompanhar todas as intervenções. |
| Coordenação pedagógica | Criar, editar, acompanhar e encerrar intervenções. |
| Equipe psicopedagógica | Registrar pareceres e acompanhar os casos autorizados. |
| Professor | Registrar observações, propor intervenções e acompanhar as ações atribuídas a ele. |
| Secretaria | Registrar atendimentos administrativos, sem acesso aos pareceres pedagógicos restritos. |
| Pais e responsáveis | Consultar apenas as orientações que a escola liberar expressamente. |

**Para a especificação dos formulários.** Definir os elementos do registro simplificado e do plano completo, inclusive quais campos serão obrigatórios. As informações citadas acima servem de referência para essa etapa.

### Plano Educacional Individualizado (PEI)

A escola pode adotar o modelo inicial da plataforma ou personalizar sua estrutura conforme o projeto pedagógico. O plano é individual, vinculado ao aluno e ao período letivo.

**Elaboração.** O plano identifica os profissionais responsáveis pela elaboração e pelo acompanhamento. Os professores participam da elaboração e das atualizações. A equipe registra a participação dos responsáveis pelo aluno e a ciência deles sobre o plano.

**Conteúdo.** A equipe registra as necessidades educacionais específicas, as potencialidades, dificuldades e habilidades do aluno. Define objetivos e metas individualizadas, estratégias pedagógicas e recursos didáticos. Registra as adaptações curriculares e avaliativas e, quando necessário, orientações específicas por disciplina.

**Evolução das metas.** A equipe acompanha periodicamente cada meta e registra a evolução observada. Os estados disponíveis para cada meta são **Não iniciada**, **Em desenvolvimento**, **Parcialmente alcançada**, **Alcançada**, **Reavaliada** e **Suspensa mediante justificativa**. A suspensão exige o registro do motivo.

**Revisões e continuidade.** A escola preserva o histórico de revisões e as versões anteriores. Pode aproveitar o plano de um ano no ano seguinte mediante revisão, mantendo o registro do período de origem.

**Relatório e sigilo.** A equipe pode emitir um relatório individualizado para impressão. A consulta, a atualização e a emissão respeitam a função, o vínculo com o aluno e a confidencialidade das informações.

### Atendimento a famílias e alunos

A escola registra no histórico de acompanhamento do aluno os atendimentos presenciais, telefônicos ou virtuais realizados com o próprio estudante, seus pais ou responsáveis. O atendimento pode ser independente ou estar vinculado a uma intervenção pedagógica. Nos dois casos, a equipe pode registrar e acompanhar os encaminhamentos e as pendências decorrentes do atendimento.

O acesso ao relato e aos encaminhamentos respeita as permissões por função e a confidencialidade das informações. O vínculo com uma intervenção preserva as restrições de acesso aos pareceres pedagógicos. A secretaria pode registrar atendimentos administrativos sem ter acesso a esses pareceres restritos.

Os campos do registro e sua obrigatoriedade serão definidos na especificação do formulário. O registro por voz fica para uma etapa futura (seção 7).

#### Acompanhamento dos encaminhamentos

Se o atendimento não exigir providências, a equipe pode encerrá-lo imediatamente. Um mesmo atendimento pode gerar vários encaminhamentos independentes. Cada encaminhamento tem um responsável (profissional ou setor), uma situação própria e um prazo opcional. O atendimento permanece em acompanhamento enquanto houver pelo menos uma pendência em aberto.

Cada encaminhamento e sua situação aparecem no painel do profissional ou setor responsável e no painel da coordenação, respeitando as permissões de acesso e a confidencialidade do relato. Quando há prazo definido, o sistema emite um aviso de vencimento. A equipe registra a resolução e o sistema mantém o histórico das alterações.

A coordenação pode cancelar um encaminhamento que tenha se tornado desnecessário, mediante justificativa. Quando a última pendência em aberto é resolvida ou cancelada, o sistema encerra automaticamente o atendimento.

A coordenação pode reabrir o atendimento mediante justificativa. O sistema preserva todo o histórico, distingue encaminhamentos resolvidos de cancelados e registra os encerramentos, as reaberturas e as respectivas justificativas de cancelamento e reabertura.

#### Encaminhamentos externos e devolutivas

O acompanhamento é facultativo. A escola pode registrar o encaminhamento pela especialidade recomendada, sem indicar ou cadastrar previamente um profissional específico. A família escolhe livremente o profissional. O fluxo funciona também quando o [profissional externo](#profissionais-externos-e-serviços-especializados) não tem login.

**Solicitação e acompanhamento.** A equipe registra o motivo, o profissional responsável pela solicitação e a especialidade recomendada. Pode definir um prazo para acompanhamento e registrar separadamente a comunicação à família e a ciência dos responsáveis.

**Andamento.** A equipe pode registrar a situação atual sem preencher todas as etapas intermediárias. Os sete estados disponíveis são **Solicitado**, **Família comunicada**, **Em acompanhamento**, **Aguardando devolutiva**, **Devolutiva recebida**, **Concluído** e **Cancelado**.

**Devolutiva e intervenção.** A equipe autorizada pode receber pareceres e documentos externos, registrar as orientações pedagógicas decorrentes da resposta e acompanhar as intervenções realizadas pela escola. O recebimento pode ser registrado mesmo quando a resposta chega por outro canal. O histórico preserva todas as movimentações, com autoria, data e hora, respeitando o sigilo dos registros e anexos.

**Encerramento.** A conclusão exige justificativa e pode ocorrer mesmo sem devolutiva. O cancelamento segue as regras de autorização e justificativa dos encaminhamentos. Quando houver atendimento vinculado, apenas a última pendência resolvida ou cancelada encerra o atendimento. Um [compromisso de retorno à família](#retorno-à-família-após-atendimento) permanece independente da resposta do profissional externo.

**Indicadores.** O painel mostra encaminhamentos pendentes, concluídos e sem retorno. A ausência de devolutiva é uma informação complementar ao estado. Por exemplo, um caso concluído sem resposta continua identificável como tal, sem voltar à fila de pendências. A equipe pode distinguir os casos que ainda aguardam resposta dos encerrados sem ela.

#### Retorno à família após atendimento

Durante o atendimento, o profissional pode registrar um compromisso de retorno à família. Ao assumir esse compromisso, a equipe cria um encaminhamento próprio, atribuído a um profissional ou setor, com prazo opcional. Quando há prazo, o sistema avisa sobre a proximidade da data e o vencimento.

A equipe registra o canal de contato (presencial, telefone, WhatsApp, e-mail, plataforma ou outro meio). Cada tentativa sem sucesso fica registrada com data, horário e observações e mantém a pendência aberta. Quando realiza o retorno, o responsável registra a devolutiva e o conteúdo comunicado, resolvendo esse encaminhamento.

O atendimento permanece aberto enquanto houver qualquer pendência. A coordenação pode cancelar o compromisso mediante justificativa. A resolução ou o cancelamento da última pendência encerra automaticamente o atendimento. Todos os registros integram o histórico individual do aluno e preservam o sigilo do atendimento.

O painel informa quantos retornos estão pendentes, quantos desses estão atrasados e quantos foram realizados. O tempo médio de resposta considera o intervalo entre o compromisso e o retorno efetivo, excluindo cancelamentos e tentativas sem sucesso como eventos de conclusão.

### Livro mensal de chamadas da secretaria

Quando o planejamento atribuir a chamada à secretaria, o secretário ou auxiliar designado poderá fazê-la na entrada dos alunos ou em sala. A responsabilidade pelo preenchimento cabe à secretaria. O professor continua registrando o conteúdo ministrado. O livro permite consultar a turma em uma tabela do mês, escolher o dia e registrar a frequência e as observações.

Depois de conferir os alunos, a secretaria registra a chamada em uma tabela semelhante à do professor. Marca quem faltou ao turno inteiro e quem teve **presença parcial**. Os demais ficam presentes ao registrar a chamada. Chegadas e saídas conhecidas depois do lançamento podem ser acrescentadas por aluno, com histórico.

Para presença parcial, a tabela deve identificar explicitamente se cada horário conta como presença ou falta. Por exemplo, para quem chegou na 2ª aula e permaneceu até a 6ª, a 1ª conta como falta e da 2ª à 6ª conta como presença. Para quem saiu após a 4ª, a 5ª e a 6ª contam como faltas. A secretaria informa o ocorrido (chegada tardia ou saída antecipada), a justificativa disponível (como solicitação dos pais, atestado ou mal-estar) e, se necessário, um comentário. A justificativa fica associada aos horários de ausência.

A escola organiza o controle de entrada e saída e define quem pode validar a ocorrência. A secretaria registra a informação já validada pelo responsável da escola. Por exemplo, ao lançar uma saída autorizada a pedido dos pais, registra a data, os horários previsto e efetivo, o ocorrido e o motivo no histórico individual do aluno. A conferência adicional pela coordenação segue a prática da instituição. Uma variação de frequência ainda sem explicação continua visível para apuração no fim do turno.

#### Entradas e saídas fora do horário previsto

A equipe autorizada registra no histórico individual cada entrada ou saída diferente do horário previsto para o aluno naquele dia e turno. O registro abrange chegadas antecipadas, atrasos, saídas antecipadas e saídas após o término previsto, mesmo que nenhuma aula tenha sido perdida.

Cada ocorrência identifica a data, o tipo de movimentação, o horário previsto, o horário efetivo, o motivo ou justificativa disponível e quem registrou. Se o lançamento for posterior, o horário efetivo do evento permanece distinto do horário de lançamento. Quando houver retirada por outra pessoa, registrar quem buscou o aluno e a autorização correspondente.

Uma saída e um retorno no mesmo dia geram registros distintos. A secretaria e a coordenação consultam a mesma ocorrência conforme suas permissões, sem duplicá-la no diário. A equipe confere as aulas efetivamente frequentadas. A diferença de horário, por si só, não gera falta nem apaga uma ausência registrada.

Durante o planejamento, a escola pode configurar tolerâncias de entrada e saída por turno ou segmento. O horário efetivo permanece no histórico mesmo dentro da tolerância. O sistema só gera o alerta de atraso quando o limite é ultrapassado. Por exemplo, com entrada às 7h e tolerância de 10 minutos, uma chegada às 7h10 fica registrada sem alerta e uma chegada às 7h11 gera alerta. A frequência continua sendo apurada por aula.

**Atrasos recorrentes.** A escola configura o período de apuração, a quantidade de atrasos por aluno que aciona cada alerta e as ações sugeridas. Para os alertas de reincidência, a escola escolhe um dos três critérios de contagem.

- **Somente atrasos injustificados (padrão).** Os atrasos justificados ficam fora da contagem.
- **Todos os atrasos.** Os atrasos justificados e injustificados entram na mesma contagem.
- **Contagens independentes.** A escola define limites distintos para atrasos justificados e injustificados.

Em qualquer modalidade, todos os atrasos permanecem no histórico, nos relatórios e nos indicadores da coordenação. Justificar um atraso não altera automaticamente a frequência das aulas efetivamente perdidas.

**Justificativa aceita após o alerta.** Quando a escola aceita a justificativa de um atraso após a emissão do alerta de reincidência, o sistema recalcula automaticamente os indicadores do período conforme o critério da escola. Se a nova contagem ainda atingir algum limite, o sistema atualiza o alerta para o nível correspondente. Se nenhum limite for atingido, encerra o alerta automaticamente. O histórico das ocorrências, dos alertas e das comunicações realizadas permanece disponível. As intervenções já iniciadas continuam ativas até a avaliação do profissional responsável.

Exemplo de configuração mensal, com valores ajustáveis pela escola.

| Atrasos acumulados no mês | Ação |
| --- | --- |
| 1 | Registrar a ocorrência individual. |
| 3 | Alertar a coordenação. |
| 5 | Sugerir contato com a família. |
| 8 | Sugerir uma intervenção pedagógica. |

A equipe decide se realiza o contato ou inicia a intervenção. O sistema não aplica penalidades automaticamente.

**Saídas antecipadas recorrentes.** A coordenação acompanha, por aluno e período, a quantidade de saídas antecipadas, os motivos e justificativas, o tempo acumulado de aula perdido e as disciplinas e horários mais afetados. Para apurar o tempo de aula perdido, considerar os horários de aula atingidos e eventual retorno no mesmo dia, excluindo intervalos. O indicador preserva a apuração da frequência por aula.

A escola configura os períodos, limites de reincidência, alertas e ações sugeridas para saídas antecipadas de forma independente dos atrasos. Aplicam-se as mesmas opções de contagem por justificativa, com apenas as saídas injustificadas por padrão, e as mesmas regras de recálculo, preservação do histórico e acompanhamento das intervenções. Não há penalidade automática.

**Retirada tardia.** A escola pode configurar um alerta para a equipe quando o aluno continuar aguardando o responsável após o fim do turno. O histórico individual registra a retirada efetiva e permite acompanhar reincidências. O alerta de espera e o horário real de saída são informações distintas.

Ao emitir o boletim, a coordenação pode incluir um resumo das ocorrências do aluno naquele período. A família vê os totais por tipo, por exemplo, “2 atrasos e 1 saída autorizada”. As datas, os motivos e as observações de cada ocorrência ficam no histórico individual, disponível à equipe autorizada.

### Segurança escolar, enfermaria e emergências

A escola pode habilitar separadamente os perfis de segurança escolar e enfermaria. Cada equipe tem sua própria [central de trabalho](#central-de-trabalho-por-setor). A escola pode delegar tarefas administrativas a profissionais autorizados, preservando os limites de acesso de cada função. Essa delegação não concede acesso automático às informações de saúde.

**Pessoas atendidas.** A equipe autorizada pode registrar uma emergência envolvendo qualquer pessoa presente na instituição, inclusive alunos, funcionários, prestadores de serviço e visitantes. Quando disponíveis, os dados do vínculo ou da visita identificam a pessoa atendida. Para alunos, os registros integram o histórico individual, com as restrições de acesso de origem. O registro de uma emergência com outra pessoa independe de matrícula escolar.

**Segurança escolar.** A equipe registra incidentes e providências adotadas. Consulta somente as informações necessárias à sua atuação. O perfil de segurança não dá acesso ao relato de enfermaria.

**Enfermaria.** Profissionais de saúde autorizados consultam as informações de saúde pertinentes ao atendimento. A [ficha de saúde do aluno](#cadastro-restrito-de-saúde-do-aluno) reúne as informações pertinentes à rotina escolar. O registro de atendimento inclui data, horário, profissional, atendimento realizado e encaminhamento.

**Contatos e encaminhamentos.** Profissionais autorizados têm acesso rápido aos contatos de emergência disponíveis. Para alunos, a equipe utiliza os [contatos de emergência](#contatos-de-emergência) na ordem de prioridade cadastrada, preservando as regras de retirada. A equipe registra comunicações com a família, tentativas de contato e respectivos resultados, encaminhamentos a serviços externos e acompanhamento pelo responsável, quando aplicável.

**Indicadores.** Cada painel apresenta, conforme as permissões, quantidades de atendimentos, ocorrências, recorrências e encaminhamentos. Consultar indicadores não libera os relatos individuais.

#### Cadastro restrito de saúde do aluno

A escola pode habilitar uma ficha individual e facultativa para apoiar o acompanhamento escolar. A ficha reúne informações relevantes para a rotina do aluno. A elaboração de prontuário clínico fica fora do escopo da plataforma.

**Informações da ficha.** A equipe autorizada pode registrar alergias alimentares, medicamentosas e outras alergias informadas, condições de saúde relevantes, restrições alimentares, físicas ou de participação em atividades e orientações recebidas de profissionais de saúde. A escola decide se habilita a inclusão de documentos anexos.

**Atualização e validação.** Na matrícula e na rematrícula, a escola pode solicitar que os responsáveis confirmem ou atualizem as informações. O responsável autorizado pode comunicar alterações pelo [portal dos responsáveis](#portal-dos-responsáveis). A equipe autorizada valida a atualização antes de incorporá-la à ficha vigente, respeitando os [limites da conferência administrativa](#escolas-sem-enfermaria-própria).

**Alertas e orientações.** Cada profissional autorizado recebe somente as informações necessárias à sua atuação. Por exemplo, o professor de Educação Física pode receber uma orientação sobre a participação em determinada atividade e a cantina pode receber a restrição alimentar pertinente. Receber o alerta ou a orientação não libera a ficha completa, os relatos clínicos ou os anexos. Esses conteúdos permanecem restritos aos profissionais de saúde autorizados.

**Permissões e auditoria.** A instituição configura separadamente as permissões de consulta, cadastro, edição e exportação, respeitando o sigilo. O sistema registra as consultas e alterações, identificando quem realizou cada ação e quando. O histórico preserva as alterações da ficha, os responsáveis pelas atualizações e as respectivas datas.

##### Escolas sem enfermaria própria

A escola pode habilitar a ficha de saúde independentemente da enfermaria. Mesmo com a ficha desabilitada e sem enfermaria, permanecem disponíveis os contatos de emergência e o registro de ocorrências e emergências, conforme as permissões da equipe.

**Conferência administrativa.** Na ausência de enfermaria, a direção designa um responsável administrativo pelo recebimento das informações e pela conferência documental e cadastral. A avaliação clínica permanece reservada aos profissionais habilitados. Ele pode verificar se a documentação foi entregue e se a atualização está pendente. A escola pode enviar lembretes aos responsáveis enquanto houver informações a atualizar. A conferência administrativa não inclui avaliação clínica nem libera o conteúdo dos documentos restritos.

**Acesso profissional.** A escola pode cadastrar profissionais de saúde conforme as regras de [profissionais externos e serviços especializados](#profissionais-externos-e-serviços-especializados). A consulta aos documentos clínicos exige permissão específica e segue as regras de sigilo e auditoria da ficha. O cadastro do profissional, por si só, não concede acesso aos documentos.

**Orientações à equipe.** A coordenação pode encaminhar orientações previamente fornecidas aos profissionais que precisam delas para suas atividades, preservando o sigilo da ficha e dos documentos clínicos.

#### Cadastro e identificação em emergências

**O atendimento tem prioridade.** Nenhuma etapa de identificação, cadastro ou preenchimento no sistema pode condicionar ou atrasar o atendimento. A equipe pode registrar a ocorrência posteriormente, mesmo que a pessoa ainda esteja sem cadastro ou com identificação incompleta.

Quando houver informações suficientes, um profissional autorizado pode completar a identificação e vincular a ocorrência ao cadastro correspondente após [conferência](#prevenção-de-cadastros-duplicados). A vinculação preserva a ocorrência original, as tentativas de contato e o histórico de alterações. A semelhança entre dados pessoais não gera vínculo automático.

| Pessoa | Contatos de emergência |
| --- | --- |
| Aluno | Usar os [contatos do aluno](#contatos-de-emergência) conforme a seção 4. |
| Funcionário | Permitir o cadastro de contatos no perfil profissional. |
| Terceirizado | Permitir contatos pessoais e da empresa contratada. |
| Visitante | Permitir cadastro facultativo de contato quando pertinente. |

A instituição pode cadastrar vários contatos por pessoa, ordenar a prioridade de acionamento e configurar lembretes periódicos para conferir os dados. Os painéis oferecem um atalho aos profissionais autorizados. O sistema restringe o acesso e registra quem consultou os contatos e quando. Para cada tentativa de contato, o histórico preserva o horário, o profissional responsável e o resultado.

### Ocorrências escolares e disciplinares

O módulo reúne registros de comportamento, conflitos entre estudantes, advertências e outras medidas disciplinares, atrasos, saídas antecipadas, ocorrências positivas e reconhecimentos. A escola configura as categorias, os níveis de gravidade e as permissões de registro e consulta. Para atrasos e saídas antecipadas, aplica-se o fluxo de validação e registro descrito no livro mensal de chamadas.

A equipe autorizada pode encaminhar uma ocorrência à coordenação e comunicar os responsáveis pela Central de Comunicações. A escola decide cada medida disciplinar por meio das pessoas competentes, conforme seu regimento. O sistema não aplica sanções automaticamente.

#### Ocorrências coletivas

A equipe autorizada pode registrar uma única ocorrência e vinculá-la a vários estudantes ou a uma turma inteira. O relato geral fica restrito à equipe autorizada. Cada estudante tem no seu histórico o vínculo com a ocorrência, as observações a seu respeito e as medidas disciplinares que lhe forem aplicadas individualmente.

Quando houver comunicação às famílias, cada uma recebe uma mensagem específica sobre seu estudante, sem o relato geral nem informações que identifiquem os demais envolvidos. A comunicação segue a modalidade definida pela escola. Na modalidade interna, nenhuma família recebe mensagem.

#### Material de apoio ao professor

O [Guia de apoio pedagógico Castilho](guia-apoio-pedagogico.md) é uma base editorial independente para um possível produto auxiliar da plataforma. Reúne orientações de atuação em sala, fichas, checklists, situações e roteiros de encaminhamento à coordenação, à família e ao apoio especializado. Novos materiais podem ampliar o guia. A inclusão de um conteúdo no guia não cria campos, etapas obrigatórias ou funcionalidades no sistema.

O sistema mantém os registros, encaminhamentos e acompanhamentos definidos nesta seção. A equipe pode solicitar apoio diretamente, sem contagem mínima de episódios. Em caso de risco, o protocolo institucional tem prioridade sobre o preenchimento de registros. A comunicação segue as permissões e as regras de sigilo da escola.

#### Comunicação de ocorrências às famílias

A escola pode configurar a modalidade de comunicação por categoria e gravidade da ocorrência.

- **Direta.** O professor registra a ocorrência e pode comunicá-la à família pela Central de Comunicações sem revisão prévia da coordenação. É o padrão para reconhecimentos positivos.
- **Supervisionada.** A coordenação revisa o comunicado e autoriza o envio à família. É o padrão para ocorrências disciplinares.
- **Interna.** O registro fica restrito à equipe autorizada, sem envio à família.

Os avisos por canais externos permanecem como evolução futura na seção 7.

### Relatório de acompanhamento individual

A escola seleciona os blocos de cada relatório. A **versão interna** apoia a equipe escolar autorizada e o Conselho de Classe. A **versão familiar** apresenta aos responsáveis apenas as informações liberadas para eles. O modelo visual e os campos de cada bloco serão definidos na especificação.

- **Situação atual.** Se selecionado, o resumo abre o relatório com a data de referência, as disciplinas abaixo da média no período, a frequência acumulada e as recuperações pendentes.
- **Percurso escolar.** Evolução do desempenho, frequência, atrasos, saídas antecipadas e entregas de tarefas.
- **Convivência.** Resumo das ocorrências positivas e disciplinares por tipo no período, preservando a identidade dos demais envolvidos.
- **Acompanhamento pedagógico.** Pareceres dos professores, intervenções e resultados, atendimentos, encaminhamentos e recomendações da coordenação.
- **Inclusão e AEE.** Quando aplicável, a versão interna pode reunir metas e registros do PEI e adaptações curriculares. Cada profissional consulta apenas o que seu perfil autoriza.

#### Sigilo por registro

| Nível | Regra de acesso |
| --- | --- |
| Compartilhável | Pode integrar a versão familiar após liberação. |
| Interno | Disponível somente à equipe escolar autorizada. |
| Restrito | Disponível somente aos profissionais especificamente autorizados para o registro. |

A escolha de um bloco e a aprovação do relatório preservam as restrições de cada registro. A versão familiar exclui registros internos e restritos de todas as saídas, inclusive impressão e exportação. O filtro também se aplica antes de compor resumos, totais, indicadores e comentários automáticos, para que não revelem informações protegidas.

#### Periodicidade e modalidades de emissão

A emissão sob demanda é o padrão. Durante o planejamento, a escola pode configurar as demais modalidades. Todas podem coexistir.

- **Sob demanda.** O profissional autorizado pode emitir o relatório a qualquer momento.
- **Periódica.** A escola escolhe a frequência mensal, bimestral, trimestral, semestral ou anual.
- **Vinculada ao boletim.** O relatório é emitido junto com o boletim no fechamento do período.
- **Excepcional.** O relatório pode ser emitido para atender a uma necessidade pedagógica específica, uma reunião ou o Conselho de Classe.

Em todas as modalidades, inclusive na emissão conjunta com o boletim, a versão familiar segue a regra de liberação do relatório escolhida pela escola.

#### Abrangência da emissão

A escola pode emitir o relatório para um aluno ou selecionar uma turma, uma série, um segmento de ensino, a escola inteira ou um grupo de acompanhamento pedagógico manual ou dinâmico. A emissão em grupo gera um relatório individual para cada aluno, com as mesmas regras de sigilo e liberação.

A coordenação pode definir uma periodicidade diferente para cada seleção. Por exemplo, pode programar relatórios bimestrais para toda a escola e mensais para os alunos em acompanhamento pedagógico.

#### Liberação e ciência da família

A escola escolhe entre liberação direta por profissional autorizado, aprovação pela coordenação **(padrão)**, aprovação pela direção ou aprovação conjunta da coordenação e da direção. A aprovação exigida deve ocorrer antes de disponibilizar ou enviar aquela versão à família.

A Central de Comunicações distingue **Disponibilizado**, **Visualizado** e **Ciência confirmada**. Registra a disponibilização e identifica o responsável, a data e a hora de cada visualização ou confirmação. A abertura do documento não confirma ciência. A confirmação exige ação expressa e vale apenas para a versão consultada. Uma nova versão não herda a ciência anterior.

#### Emissão, correção e guarda

Cada emissão definitiva, interna ou familiar, preserva uma cópia fiel do conteúdo emitido, identificador único, data e hora, emissor, período de referência, filtros e blocos selecionados, versão do modelo, aprovações e código de verificação de integridade. A cópia permanece inalterada durante sua guarda, inclusive quando os dados de origem mudam. O código de integridade complementa a cópia.

Correções geram nova versão vinculada à anterior. A nova versão familiar segue a regra de liberação da escola. Definir a política de retenção, descarte e atendimento aos direitos dos titulares na etapa de governança documental, considerando a finalidade e os prazos de guarda aplicáveis a cada documento.

## 7. Decisões por especificação e evolução futura

### Decisões do núcleo

Levar as questões que mudam o resultado do usuário à revisão das jornadas. As escolhas técnicas e o detalhamento posterior seguem a [ordem de revisão](planos/plano-inicial.md#etapas).

| Assunto | O que falta definir ou confirmar |
| --- | --- |
| Reposições (R3.4) | Para pedidos do aluno, já existem confirmação pela coordenação ou automática e agendamento direto pela coordenação. O limite de vagas é opcional por data. Na especificação do pedido pelo aluno, detalhar sua conclusão e o tratamento de vagas quando houver limite. |
| Justificativas e atas | No diário, a responsabilidade, a guarda dos comprovantes e a comunicação ao professor estão definidas na seção 6. Avaliar a viabilidade de implementação e o custo operacional do lançamento único por período (seção 6). Para ausência em prova, detalhar os campos mínimos conforme o fluxo da seção 3. Para o conselho, preservar o conteúdo da ata definido na seção 4. |

### Validação institucional e etapas posteriores

#### Controle de acesso físico por credencial

Evolução opcional aprovada para etapa futura. A escola poderá vincular uma credencial ao cadastro do funcionário, inclusive de quem não utiliza o sistema. Poderá usar o crachá com tag de proximidade (RFID), cartão ou dispositivo compatível com NFC ou código QR impresso ou digital sujeito a validação. A biometria dependerá de avaliação de privacidade.

- **Pontos de acesso.** Profissionais habilitados poderão cadastrar e administrar portas, fechaduras e equipamentos compatíveis em painel próprio, por exemplo no portão, na secretaria e nos laboratórios.
- **Autorizações.** A escola poderá liberar ambientes por função ou por pessoa, definir dias e horários e conceder acessos temporários. A autorização física é independente das permissões de uso do sistema.
- **Ciclo da credencial.** A equipe poderá bloquear uma credencial perdida ou extraviada e substituí-la sem alterar a matrícula funcional. Ao terminar o vínculo, o sistema revogará automaticamente os acessos físicos correspondentes.
- **Histórico.** O sistema manterá registros de acessos autorizados e recusados. A abertura de uma porta interna não gera automaticamente entrada ou saída da escola, presença em aula ou registro de jornada.
- **Integração.** Um módulo independente permitirá integrar equipamentos de diferentes fabricantes. A escolha dos equipamentos e a especificação técnica ficam para essa etapa.

#### Triagem do adendo D01–D50

**Leitura do adendo.** AD-D identifica a numeração do material recebido. Os grupos registram decisões por assunto. Nenhum grupo comprova aprovação integral dos itens de origem.

| Referência | Situação documental |
| --- | --- |
| AD-D01–D10, D11–D13, D17, D19–D20, D26, D30, D35–D43, D46–D47 | 29 códigos agrupados nas quatro frentes abaixo. Consultar o texto de cada frente para separar regra aprovada e detalhamento futuro. |
| AD-D44 e AD-D48 | 2 propostas de ampliação sem aprovação registrada. |
| AD-D49 | 1 referência mista. O fechamento com conferência e histórico está aprovado. A ampliação relativa à reabertura permanece proposta. Conferir o texto de origem para delimitar os detalhes. |
| AD-D14–D16, D18, D21–D25, D27–D29, D31–D34, D45 e D50 | 18 códigos sem remissão específica. Recuperar o adendo antes de atribuir conteúdo ou estado. |

**Registro de 14/12/2026.** O adendo reúne sugestões. A prioridade abaixo orienta a discussão e depende do recorte que Daniel escolher.

| Frente | Decisão ou encaminhamento |
| --- | --- |
| Publicação de notas (D19–D20) | Publicação imediata por padrão, pelo professor ou pela coordenação (seção 4). A correção segue o mesmo modo de publicação. Conferir separadamente ausência, justificativa, valor da nota e publicação. |
| Fechamento acadêmico (D11–D13, D17, D26, D35, D49) | A coordenação confirma o fechamento com base nas justificativas registradas (seção 1). Toda aula ministrada exige chamada registrada antes do fechamento oficial. Com média atingida e frequência abaixo do mínimo aplicável, a consolidação automática fica bloqueada até a análise da coordenação (seção 4). A coordenação registra o parecer e as correções no histórico. Se a correção restabelecer o mínimo, a pendência de frequência se encerra automaticamente. Caso contrário, permanece aberta até a deliberação da instância competente. |
| Permissões por ação (D01–D10, D30, D46–D47) | A seção 1 define as [permissões para encaminhamentos](#permissões-para-encaminhamento-de-demandas). Para a primeira fatia, nomear quem consulta, lança, corrige e valida, com qual alcance. O vínculo temporário e as permissões de lançamento do substituto estão definidos na seção 6. A mesma seção define as correções pelo titular após seu retorno. O substituto pode consultar e reaproveitar o planejamento do titular. Alterar o original exige autorização da coordenação. Os acessos a atestados e orientações já têm regras próprias. A seção 6 define as permissões de intervenção pedagógica e reserva os campos dos dois formatos para a especificação. |
| Documentos e comunicação (D36–D43) | O boletim parcial e o definitivo já têm emissão individual e versão datada. O boletim é o primeiro documento. A seção 4 define as permissões por perfil. A seção 4 define os três modos de publicação e a autorização para boletins parciais. A republicação segue a seção 4. O acesso às versões anteriores segue as permissões da seção 4. A ciência dos responsáveis é opcional por comunicado (seção 6). A emissão em lote e as opções de arquivo estão definidas na seção 4. A escolha do conteúdo e do modelo visual do boletim ficou para uma etapa posterior. Detalhar a numeração e as exportações na especificação correspondente. |

Preservar o registro simplificado do conselho por disciplina, com instância decisora e unanimidade ou maioria quando houver votação. A proposta D44 acrescentaria quórum, votos e abstenções. D48 e D49 também acrescentariam etapas ao tratamento de exceções e à reabertura. Essas ampliações dependem de nova decisão. Prévia de recálculo, verificação de restauração e registros técnicos de acesso devem ser detalhados nas fatias de arquitetura, dados e segurança.

| Assunto | Encaminhamento |
| --- | --- |
| Implantação na primeira escola (PB) | Conferir o regimento e o documento de hierarquia para validar responsáveis formais, delegações e acesso a históricos antes de ativar as regras da instituição. |
| Atas | Avaliar assinatura digital em etapa posterior. A ata impressa e o registro virtual pelo professor já estão previstos. |
| Planejamento de aulas | Detalhar o pedido opcional de aula extra, inclusive data e horário, e a eventual métrica de comparação entre planejado e realizado. |
| Evolução | Avaliar modelos prontos de configuração e, em etapa futura, depósito de provas, elaboração de avaliações objetivas e leitura de gabaritos. O aviso por e-mail de ajustes solicitados tem regra definida na seção 2. |
| Comunicação de ocorrências | Possibilidade de usar o registro de uma saída validada para avisar os responsáveis por WhatsApp ou e-mail. O histórico do aluno poderá reunir a ocorrência e o registro do aviso. Definir quais ocorrências admitem aviso externo e como acionar cada canal, respeitando a modalidade definida na seção 6. |
| Acompanhamento do aluno | A seção 6 define as duas versões do relatório e o resumo opcional de ocorrências. Detalhar campos, apresentação e critérios de acesso por perfil na especificação. |
| Gestão documental compartilhada | Na revisão de arquitetura, planejar um módulo comum de versionamento, integridade, sigilo, aprovação e ciência para boletins, relatórios, atas, pareceres, atendimentos, planos de intervenção, documentos institucionais, declarações e históricos. Preservar as regras próprias de cada documento. Detalhar armazenamento, controle de acesso, retenção e descarte nas especificações correspondentes. |
| Assistente pedagógico com IA | Avaliar futuramente o uso opcional do guia como referência para sugerir estratégias, organizar relatos e apoiar a redação de encaminhamentos. A decisão pedagógica e a revisão do texto cabem ao profissional. A forma de disponibilizar o guia na plataforma permanece em aberto. |
| Registro de atendimentos por voz | O módulo de atendimentos está aprovado na seção 6. Como evolução futura, permitir que o profissional dite o relato e use a transcrição e a revisão assistida por IA. O profissional confere e corrige o texto antes de salvar. |
| Integrações da carteirinha | Avaliar futuramente o uso do QR Code no controle de entrada e saída, na biblioteca, em eventos e em outros serviços escolares. |
| Crachá funcional e acesso físico | [Controle de acesso físico por credencial](#controle-de-acesso-físico-por-credencial) aprovado para etapa futura, com adesão opcional da escola. |
| Chamada e portaria | Em horizonte de longo prazo, avaliar um serviço opcional de presença com reconhecimento facial por câmera, catraca ou outra forma de biometria. Ao especificar essa fatia, preservar a separação entre circulação, frequência por aula e jornada e definir como usar as passagens apenas como apoio à conferência, como tratar marcações ausentes e como proteger os dados biométricos dos alunos. |

Nas próximas conversas, incorporar as decisões confirmadas na seção correspondente, atualizar o ponto de retomada e retirar das questões abertas o que já tiver sido resolvido.

## 8. Inventário externo para discussão de escopo

Origem: “Inventário funcional de referência para um sistema de gestão escolar”, apresentado pelo proprietário. Os códigos F01–F55 pertencem a esse levantamento de capturas estáticas do Athena. Parte da evidência vem apenas de menus, descrições ou componentes compartilhados. A tabela resume a comparação para discussão. Aceitação de escopo, prioridade e regras de cada fatia dependem de decisão posterior.

| Referência | Relação com o Castilho e questão para avaliar |
| --- | --- |
| F01–F08 · Alunos e responsáveis | Há busca e cadastros básicos de aluno, responsável e professor. A seção 4 define os vínculos com responsáveis, a atualização cadastral, o transporte, as autorizações e os impedimentos de retirada. Vale avaliar o histórico anterior. A seção 4 define a finalidade da foto e o acesso ao carômetro da turma. A carteirinha individual admite emissão física e digital, inclusive em lote, e verificação por QR Code. A seção 4 define as consultas pública e interna. As permissões por perfil e os canais de solicitação de segunda via estão definidos na seção 4. A seção 4 também contempla envio individual, captura por câmera e importação em lote. Dados detalhados de endereço, guarda e observações restritas pedem finalidade e visibilidade próprias. |
| F09–F13 · Matrícula e vida escolar | Matrícula, saída, transferência, progressão manual e indicação de disciplinas de dependência têm base no projeto. A seção 4 diferencia o número de matrícula do ID do aluno. A seção 4 também define a efetivação com pendências documentais e a rematrícula pelo portal. Detalhar o acompanhamento posterior da dependência. |
| F14–F15 · Saúde e inclusão | Para prova adaptada, a decisão do Castilho está na seção 4: indicadores no cadastro e orientação pedagógica no perfil. A seção 4 define os contatos de emergência e o histórico das tentativas de contato. A seção 6 define [segurança escolar, enfermaria e emergências](#segurança-escolar-enfermaria-e-emergências) e a [ficha de saúde facultativa](#cadastro-restrito-de-saúde-do-aluno), disponível inclusive em [escolas sem enfermaria própria](#escolas-sem-enfermaria-própria), com orientações por função e histórico de consultas e alterações. O [cadastro e a identificação em emergências](#cadastro-e-identificação-em-emergências) abrangem pessoas sem matrícula ou cadastro prévio e permitem registro posterior. |
| F16–F20 · Financeiro | A seção 4 define os vínculos e as duas modalidades de consulta dos responsáveis financeiros. A seção 6 prevê registro de pagamentos e isenções de eventos, com integração financeira futura. Detalhar cobranças, descontos, parcelamentos, rateios e conciliação com o setor responsável na especificação do módulo financeiro. |
| F21–F25 · Estrutura acadêmica | Anos, turmas, disciplinas, docentes e ofertas têm base existente. Calendário, períodos e regras pedagógicas já estão em discussão. A seção 6 contempla projetos, eventos e atividades complementares. Detalhar tabelas auxiliares, departamentos e demais ofertas extracurriculares. |
| F26–F30 · Registros acadêmicos | Há acompanhamento de notas, resultados, relatórios e diário de aulas. Chamada individual por aula é uma necessidade definida. A seção 6 define as comparações iniciais. O histórico escolar oficial e os critérios de comparação exigem detalhamento. |
| F31–F34 · Documentos e obrigações | A seção 4 prevê seis documentos escolares com modelos personalizáveis. Definir com a secretaria os requisitos e a ordem de entrega. Relatórios de pessoal, Censo e exportações institucionais dependem dos destinatários e formatos requeridos. A referência não identificou o conteúdo dos XMLs. |
| F35–F38 · Indicadores | Há filtros e painéis acadêmicos. O painel de matrículas, vagas e enturmação da seção 4 inclui ocupação por turma e turno e situações críticas. A seção 4 também prevê filtros, ações por indicador, comparações históricas, impressão e exportações em PDF e Excel. |
| F39–F43 · Captação e CRM | A seção 4 inclui acompanhamento de interessados, pré-matrícula, reservas com prazo e lista de espera. Campanhas e demais recursos de captação continuam em avaliação. |
| F44–F47 · Portaria | O [cadastro geral e a portaria](#cadastro-geral-de-pessoas-e-portaria) abrangem quem frequenta a escola. A seção 1 define entradas, saídas, autorizações, crachás, painel, alertas e histórico. As integrações com equipamentos ficam para etapa futura. As seções 4 e 6 tratam da saída desacompanhada, das restrições de retirada e do alerta de retirada tardia. O registro de presença em cada aula é necessário para a regra de assiduidade da seção 5. A [regularização da portaria](#regularização-e-controle-da-portaria) inclui alertas de duplicidade, conferência diária, correção justificada e histórico. |
| F48–F50 · Horários | A oferta de disciplina e a atribuição docente já fornecem parte dos dados. A seção 6 define montagem manual, conflitos, distribuição docente, publicação por perfil, operação da grade, banco de reposições, exportações e histórico. A geração automática com ajustes manuais fica para evolução futura. |
| F51–F55 · Recursos gerais | Escola/ano, impressão e exportações têm usos existentes. A seleção local de área é distinta de conta individual autorizada. Avaliar comunicação, suporte, privacidade e recursos como QR code no contexto de cada fluxo. |

Fontes de comparação: [cadastros e matrículas](entregas/e2a-cadastros.md), [diário e limites do incremento](entregas/e3-diario-de-aulas.md), [navegação proposta](design/navegacao-modulos.md) e [tarefas documentais, incluindo DOC-02](especificacoes/tasks/README.md). A comparação é de escopo, com inspeção estática de rotinas do aplicativo.

## Histórico de retomada

Registro anterior preservado para consulta. A orientação vigente fica no início do documento.

**Resumo acumulado de 16/12/2026.** O calendário, a composição das avaliações, o diário por horário e as justificativas por período já têm regras registradas nas seções 1 a 6. A seção 7 reúne os detalhes por fatia e a triagem do adendo D01–D50. Os três modos de publicação de notas estão definidos na seção 4. As correções seguem o modo de publicação escolhido pela escola. A publicação da agenda está definida na seção 2. O fechamento oficial com pendências justificadas está definido na seção 1. A frequência de uma aula ministrada precisa ser regularizada (seção 6). Uma chamada pendente de aula ministrada bloqueia o fechamento oficial, mesmo com justificativa de atraso. O painel diário da coordenação permite detalhar os alertas de frequência até as aulas de cada aluno (seção 6). Os alertas críticos permanecem visíveis aos responsáveis mesmo com a personalização individual. O professor ativa o controle individual de entregas por tarefa (seção 6). A consulta das tarefas pelos responsáveis vem habilitada por padrão. A tarefa pontuada integra a avaliação qualitativa. O professor escolhe por atividade entre pontuação integral automática por entrega e atribuição individual. O professor decide se aceita entregas em atraso e quantos pontos atribui. Ao vencer o prazo, as entregas pendentes passam automaticamente a “Não entregue”. A dispensa justificada de atividade pontuada tem três opções na seção 6. O painel de tarefas por turma e o histórico individual estão definidos na seção 6. A coordenação configura os canais e os eventos dos avisos de tarefas às famílias. A Central de Comunicações da Escola foi aprovada como módulo compartilhado (seção 6). A escola pode solicitar confirmação de ciência por comunicado. A seção 4 define o bloqueio por frequência insuficiente com média atingida. O registro da análise pela coordenação está definido na seção 4. O encerramento da pendência de frequência está definido na seção 4. A substituição temporária está definida na seção 6. A seção 6 também define as correções pelo titular após o retorno. O acesso do substituto ao planejamento está definido na seção 6. As permissões padrão do boletim estão definidas na seção 4. A seção 4 define a publicação dos boletins. A republicação de boletins corrigidos está definida na seção 4. O acesso às versões anteriores está definido na seção 4. A emissão em lote está definida na seção 4. Em etapa posterior, escolher o conteúdo e o modelo visual do boletim. Os oito grupos de indicadores, as regras dos alertas e o Plano de Intervenção Pedagógica foram aprovados (seção 6). O registro simplificado é o padrão. As permissões de intervenção estão definidas na seção 6. O módulo de atendimento a famílias e alunos foi aprovado (seção 6). O acompanhamento dos encaminhamentos está definido na seção 6. Um atendimento pode gerar vários encaminhamentos independentes. O encerramento automático e as regras de cancelamento e reabertura estão definidos na seção 6. Definir os campos de intervenções e atendimentos ao especificar os formulários. O módulo de ocorrências escolares e disciplinares está aprovado (seção 6). As modalidades de comunicação de ocorrências estão definidas na seção 6. As ocorrências coletivas estão definidas na seção 6. O relatório de acompanhamento individual e suas regras de sigilo, emissão e ciência estão definidos na seção 6. A seção 6 também define as quatro modalidades de emissão. A coordenação pode definir a periodicidade por seleção de alunos. Os grupos manuais e dinâmicos estão definidos na seção 6. A saída automática do grupo mantém as intervenções ativas. O retorno automático ao grupo e o acompanhamento da reincidência estão definidos na seção 6. A seção 6 define a consolidação dos fatores de risco e o ajuste de prioridade. Uma intervenção pode atender a vários alertas do mesmo aluno, com encerramento individual (seção 6). As intervenções coletivas têm registro único e acompanhamento individual (seção 6). A composição das intervenções coletivas está definida na seção 6. O guia de observação e encaminhamento é uma referência opcional. Reunir novos materiais no [guia paralelo](guia-apoio-pedagogico.md). A matriz institucional de responsabilidades foi aprovada para todo o Castilho (seção 1). A distribuição dentro do setor está definida na seção 1. A transferência entre setores está definida na seção 1. A hierarquia inicial de acessos foi aprovada na seção 1. O guia de deveres foi analisado. A estrutura flexível de funções foi aprovada na seção 1. Cada profissional com acesso ao sistema usa uma conta por instituição para todas as funções que exerce nela. A alternância automática e manual de funções está definida na seção 1. Escolas distintas exigem logins diferentes. O cadastro de funcionários está definido na seção 1. A seção 4 define a permanência do número de matrícula até a saída ou conclusão. A matrícula funcional usa a data de admissão (seção 1). Os prefixos A e F e as sequências diárias independentes foram aprovados (seções 1 e 4). Reingresso e readmissão preservam o ID interno e geram nova matrícula. A conferência de duplicidades foi definida na seção 1. O carômetro da turma está definido na seção 4. O cadastro e a atualização das fotos estão definidos na seção 4. As permissões sobre fotografias e a aprovação dos envios pelo portal estão definidas na seção 4. A seção 4 define a conservação das fotos substituídas. A estrutura e a emissão da carteirinha estudantil estão definidas na seção 4. A seção 4 define os dois níveis de verificação pelo QR Code. A validade, a renovação e a segunda via da carteirinha estão definidas na seção 4. As permissões da carteirinha e os canais de solicitação da segunda via estão definidos na seção 4. A seção 4 define os cinco tipos de vínculo por aluno (F01–F08). O portal dos responsáveis usa uma conta por instituição e respeita as permissões por aluno. A seção 4 define a ativação do portal por vínculo. O acesso financeiro exige autorização específica por aluno. As modalidades de consulta compartilhada e individualizada estão definidas na seção 4. Os contatos de emergência estão definidos na seção 4. A seção 4 define as autorizações de retirada e a seção 6, o registro dos horários reais de entrada e saída. A tolerância de entrada e saída está definida na seção 6. Os alertas de reincidência estão definidos na seção 6. A seção 6 define os três critérios de contagem. O recálculo por justificativa posterior está definido na seção 6. As saídas antecipadas têm acompanhamento e alertas próprios na seção 6. Saída desacompanhada, restrições de retirada, transporte e atualização cadastral estão na seção 4. A retirada tardia está na seção 6. A seção 4 define pré-matrícula, lista de espera, documentação, efetivação com pendências, rematrícula e emissão de documentos. A seção 4 define a gestão de vagas e turmas, a enturmação manual e o painel de matrículas. Os oito itens do painel de matrículas foram aprovados na seção 4. A seção 6 define a grade semanal, o limite de aulas seguidas e as preferências de distribuição. A seção 6 define os limites docentes, as simulações e o painel da grade. A gestão operacional da grade e o banco de reposições estão definidos na seção 6. A seção 6 define a reposição de aulas e o painel de carga horária. A seção 6 define projetos pedagógicos e atividades complementares. A organização e o painel de eventos estão definidos na seção 6. A gestão e o encerramento dos eventos estão definidos na seção 6. A seção 6 define a gestão e o acompanhamento docente. O registro facultativo de reuniões e encaminhamentos está definido na seção 6. A passagem de turno está definida na seção 6. A seção 6 também define as orientações institucionais e o controle de ciência. O retorno à família após atendimento está definido na seção 6. A revisão facultativa de procedimentos está definida na seção 6. A seção 1 define os limites de compartilhamento entre equipes. Os dez perfis padrão e o cadastro de toda a equipe estão definidos na seção 1. A seção 1 define o cadastro geral e a circulação, separados da frequência por aula e da jornada dos funcionários. A seção 1 define a conferência diária e a regularização da portaria. A matriz da portaria está aprovada na seção 1. O acesso físico por credencial foi aprovado como evolução opcional na seção 7. A seção 1 define as permissões para encaminhamentos. A arquitetura registra a independência dos setores e as consultas por demanda. A central de trabalho por setor está definida na seção 1. A seção 6 define os perfis opcionais de segurança escolar e enfermaria e o registro de emergências com qualquer pessoa presente na instituição. A seção 6 permite registrar emergências posteriormente e completar a identificação sem atrasar o atendimento. A seção 6 define a ficha de saúde facultativa, a validação das atualizações e o compartilhamento de orientações. A seção 6 também define o funcionamento sem enfermaria própria. A seção 1 define o módulo opcional de profissionais externos, inclusive o uso sem login externo. A seção 6 define os encaminhamentos externos, a escolha do profissional pela família e a conclusão justificada sem devolutiva. A seção 6 define o [Plano Educacional Individualizado (PEI)](#plano-educacional-individualizado-pei), a personalização do modelo e os estados das metas. A seção 4 prioriza o [registro resumido do AEE e os avisos aos professores](#aee-e-orientações-aos-professores). A [proposta de prioridades P1, P2 e P3](planos/plano-inicial.md#prioridades-de-entrega) cobre F01–F55. Retomar a [revisão das cinco jornadas e seus fluxogramas](jornadas/jornadas-iniciais.md#percurso-escolar-em-revisão). O recorte permanece proposto. A discussão da stack e as justificativas de arquitetura virão depois da revisão e antes das especificações. O assistente de IA é uma possibilidade futura (seção 7). A gestão documental compartilhada seguirá para revisão de arquitetura (seção 7).
