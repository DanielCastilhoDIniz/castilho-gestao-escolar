# Plano inicial de revisão e desenvolvimento do Castilho

## Prioridades de entrega

**Etapa B aprovada em 17/12/2026.** O recorte da gestão acadêmica básica está definido em [CON-D2](../constitution.md#7-decisões-em-aberto). A ordem detalhada de outros módulos em P2 e P3 continua como recomendação.

**Meta de P1.** Planejar o ano completo para ensino fundamental e médio e validar primeiro o ensino médio, com entregas por período. A equipe interna precisa registrar aulas, frequência e notas, calcular médias e emitir boletins. Cadastros, acessos e configurações sustentam esse percurso. O boletim é o primeiro documento. As demais emissões serão incorporadas progressivamente. Alunos e responsáveis não precisam de login nesta primeira entrega.

### P1 — Percurso essencial

| Ordem | Resultado para a escola | Evidência de aceite a preparar |
| --- | --- | --- |
| 1. Acesso e contexto | Direção delega funções. Coordenação e professor trabalham no ano, turma e disciplina autorizados. | Um professor acessa sua turma e recebe negativa em outra. A troca de contexto não mistura instituições. Documentar recuperação e compatibilidade dos dados antes de qualquer mudança de persistência. |
| 2. Estrutura e matrícula | A escola configura calendário, períodos, critérios de avaliação e grade manual. Vincula docentes, alunos e responsáveis e faz a enturmação. | A turma exibe os alunos vigentes na data. A matrícula mantém o histórico. A equipe autorizada consulta contatos e publica orientações essenciais de inclusão no perfil. |
| 3. Diário e chamada | O responsável registra aulas e frequência por horário. A coordenação acompanha justificativas e pendências. | Em dois horários do mesmo dia, uma ausência parcial afeta apenas a aula correspondente. Distinguir chamada confirmada sem faltas de chamada ausente. A segunda impede o fechamento. |
| 4. Avaliações e resultados | Professor lança notas. A coordenação acompanha ausências, reposições e recuperações. A escola confere as médias calculadas por disciplina e período. | Distinguir zero, campo vazio, ausência em análise e NC histórico. Conferir pesos, arredondamento e manutenção da melhor nota. Uma correção preserva autoria e valor anterior. |
| 5. Fechamento e boletim | Coordenação revisa pendências e fecha o período. A equipe emite o boletim individual. | Aluno pendente pode receber boletim identificado como parcial. Conferir bloqueios, justificativas, reabertura e emissão de nova versão datada. Antes do fechamento anual, validar frequência, prova final, conselho e progressão aplicáveis à escola. |

O histórico de alterações, a autorização por operação e o sigilo acompanham cada entrega. A ordem acima descreve dependências. A revisão das jornadas precede as decisões técnicas e as especificações.

### P2 e P3 — Escopo posterior

| Grupo do [inventário funcional](../decisoes-pedagogicas.md#8-inventário-externo-para-discussão-de-escopo) | P2 — Complementos após a operação básica | P3 — Evoluções e integrações |
| --- | --- | --- |
| F01–F15 · Pessoas, matrícula e inclusão | Portais do aluno e dos responsáveis, carteirinhas, ficha de saúde, PEI completo, acompanhamento do AEE e profissionais externos. | Integrações da carteirinha com serviços externos. |
| F16–F20 · Financeiro | Financeiro em entrega posterior à gestão acadêmica básica. | Integrações de cobrança e conciliação. |
| F21–F34 · Acadêmico e documentos | Planejamento reutilizável, tarefas, gestão de envio de provas, solicitação de reposição pelo aluno, documentos adicionais e relatórios de acompanhamento. | Elaboração de provas, leitura de gabaritos e assinatura digital. |
| F35–F47 · Gestão e circulação | Indicadores avançados, atendimentos, central por setor, reuniões, captação, reservas, portaria manual, segurança e enfermaria. | Catracas, credenciais eletrônicas, biometria e IA. |
| F48–F55 · Horários e recursos gerais | Ajustes avançados de grade, banco de reposições e comunicação ampliada. | Geração automática de horários e integrações externas de mensagens. |

Se uma função posterior for indispensável à primeira escola, antecipar apenas a operação necessária. Por exemplo, uma adaptação de prova exige que o professor receba a orientação desde P1. A gestão completa de metas do PEI pode vir depois.

### Lacunas que afetam P1

| Quando resolver | Quem e qual decisão ou evidência falta |
| --- | --- |
| Escopo aprovado | Ensino médio primeiro, com equipe interna. A unidade e a escola de validação serão identificadas na preparação institucional. |
| Antes da especificação de cada operação | Escola e produto identificam os perfis que consultam, lançam, corrigem e validam, inclusive o responsável pela chamada e o alcance de cada vínculo. Selecionar as opções da primeira escola sem reabrir as regras configuráveis da plataforma. |
| Antes de compartilhar dados reais | Engenharia define identidade, autorização em camada confiável, isolamento e plano de recuperação. A seleção local de área não comprova controle de acesso. |
| Antes do lançamento de notas | Produto diferencia ausência em análise, campo vazio e zero, e confirma campos da justificativa. Se a importação for incluída, a equipe técnica verifica separadamente a compatibilidade com o NC histórico, apresentado e gravado como zero no aplicativo anterior. |
| Antes da homologação | Direção e coordenação confrontam parâmetros, alçadas, transferências, regras de frequência e resultados com o regimento e o PPP da escola piloto. Validar o modelo do boletim e os documentos indispensáveis. |

## Etapas

**Situação em 17/12/2026.** [Auditoria documental registrada](../auditoria-documental.md). Revisar as divergências e os limites do piloto antes de prosseguir. Os [seis percursos e sete fluxogramas](../jornadas/jornadas-iniciais.md#percurso-escolar-em-revisão) aguardam revisão com a escola. O recorte básico foi aprovado. A revisão documental da Etapa C aguarda validação institucional. O aplicativo anterior serve apenas como fonte de ideias. Suas telas, regras, código e tecnologias não constituem a base obrigatória do novo produto. Os dados e backups existentes ficam preservados.

| Ordem | Trabalho | O que revisar antes de avançar |
| --- | --- | --- |
| 1 | Consolidar decisões, lacunas, PPP, princípios e responsabilidades. | Distinguir decisões aprovadas, opções da escola, propostas e registros históricos. |
| 2 | Esboçar as jornadas principais e os fluxogramas. | Acompanhar um caso realista com os responsáveis de cada etapa. Rever exceções, sigilo, pendências e o resultado para cada pessoa. Confirmar o recorte prioritário. |
| 3 | Com os fluxos revisados, comparar e justificar a stack e o desenho arquitetural. | Relacionar cada escolha às jornadas. Comparar alternativas em segurança, isolamento, desempenho, custo, acessibilidade, manutenção e operação. Registrar vantagens, limitações, alternativas descartadas e condições de revisão. |
| 4 | Após revisão das justificativas técnicas, propor o recorte de cada entrega, revisar a navegação e redigir as especificações formais. | Conferir a origem das regras e aprovar o comportamento esperado por fatia. |
| 5 | Derivar tarefas das especificações aprovadas. Implementar somente quando solicitado. | Revisar dependências, qualidade, proteção de dados e evidências de entrega. |

**Resultado da primeira leitura documental.** A Etapa B resolveu CON-D2 após a leitura inicial. As decisões pedagógicas descrevem as regras de funcionamento. O inventário antigo e as especificações anteriores servem para levantar perguntas. A análise do NC histórico só interessa à compatibilidade de dados caso seja necessário importá-los. A nova regra de ausência parte das decisões pedagógicas.

**Próxima ação.** Validar com a escola os [pontos de J01 a J06](../jornadas/jornadas-iniciais.md#pontos-para-validação-com-a-escola), preservando os parâmetros configuráveis. Registrar divergências e responsáveis antes de discutir stack e arquitetura.

## Da decisão pedagógica à entrega

Adaptação do guia de governança em 13/12/2026. Usar este fluxo à medida que cada fatia for priorizada. A sequência da seção Etapas orienta a preparação do projeto antes de iniciar as especificações.

| Momento | Quem responde | Onde registrar e o que permite avançar |
| --- | --- | --- |
| Discussão de produto | Daniel confirma as regras do Castilho. A escola valida suas próprias atribuições e os valores que adotará. | Nas [decisões pedagógicas](../decisoes-pedagogicas.md), registrar a regra, o responsável na escola, o padrão e o que é configurável. Manter a próxima dúvida no ponto de retomada. Referenciar a [revisão de lacunas](../revisao-lacunas-pedagogicas.md) quando houver proposta em aberto e o [PPP](../ppp-cruzamento-e-horarios.md) quando a validação for institucional. |
| Escolha da fatia | Daniel prioriza o resultado para o usuário. | No plano, indicar o percurso que será entregue, quem o usará e quais dependências afetam essa entrega. Consultar o inventário e as jornadas quando pertinentes. Identificar separadamente o comportamento já observado, a regra desejada e as decisões ainda abertas. |
| Revisão das jornadas | Equipe escolar e Daniel conferem os esboços. | Registrar decisões e exceções nas jornadas e revisar os fluxogramas. |
| Justificativa técnica | Daniel avalia as alternativas documentadas pela equipe. | Registrar a comparação da stack e as decisões arquiteturais com suas consequências e vínculos às jornadas. |
| Especificação | Quem redige a SPEC reúne as regras aplicáveis. Daniel valida o comportamento esperado. | Em `docs/especificacoes/`, vincular a origem de cada regra, atores, permissões, estados e exemplos verificáveis. Uma decisão em aberto acompanha a fatia cujo aceite depende dela. Se uma regra mudar, rever os critérios e as tarefas vinculadas. |
| Plano técnico e execução | O responsável pela tarefa identifica os componentes afetados e propõe a solução. Daniel decide mudanças de escopo e escolhas arquiteturais relevantes. | Usar a [arquitetura](../architecture.md) e o [registro de decisões](../projeto/07-decisoes-e-rastreabilidade.md). Para uma escolha relevante, registrar contexto, alternativas, decisão, responsável, data, consequências e quando revê-la. Em cada [tarefa](../especificacoes/tasks/README.md), ligar a SPEC ao resultado esperado, dependências e evidência de aceite. |
| Validação, entrega e operação | Quem executou relata a evidência. Daniel aprecia o resultado e decide sobre publicação. | Usar os [critérios de qualidade](../quality-gates.md). No registro em `docs/entregas/`, indicar critérios atendidos, verificação realizada, limitações e trabalho restante. Quando houver uma publicação autorizada, registrar a versão, o responsável, o que observar e como recuperar a versão ou os dados. Vincular os procedimentos de [operação](../operacoes/operacao-local.md). |

**Exemplo de rastreabilidade para o diário.** A seção 6 das decisões pedagógicas atribui à coordenação um único lançamento de justificativa por período, e o item 6.2 da revisão distingue a justificativa da presença observada. Uma futura SPEC pode usar o seguinte critério: um atestado de segunda a quarta justifica as faltas desse aluno nesses três dias, inclusive uma falta lançada depois. Uma presença na terça continua registrada como presença. A tarefa deverá registrar a evidência desse cenário com dados fictícios. A viabilidade e o custo do lançamento único continuam em avaliação.

### Revisão proporcional ao impacto

**Segurança e arquitetura por fatia.** Na especificação, registrar quem pode consultar e alterar cada informação, o alcance por instituição e setor, os dados restritos e as ações que exigem histórico. Incluir critérios de aceite para acessos permitidos e negados. Na revisão técnica, aplicar os [critérios de código limpo e arquitetura limpa](../quality-gates.md) e avaliar as dependências entre módulos e o custo das consultas. A aprovação de um fluxo de produto mantém em aberto a escolha da tecnologia.

**Investigação técnica (spike).** Quando uma incerteza afetar uma decisão de arquitetura, propor uma investigação curta vinculada à especificação. Registrar a pergunta, o limite de tempo, os dados fictícios necessários, a evidência esperada e, ao concluir, os resultados e a recomendação. Por exemplo, avaliar se o volume do histórico de outro setor afeta a abertura da [central de trabalho](../decisoes-pedagogicas.md#central-de-trabalho-por-setor). A decisão técnica e a implementação seguem a revisão da fatia.

Registrar o risco na própria tarefa ou plano, com sua causa e a forma de verificá-lo. Uma alteração de texto pode ser conferida por leitura e revisão dos links. Uma mudança em cálculo, fechamento ou permissão pede exemplos de limite e de acesso por perfil. Se afetar escrita de dados, incluir compatibilidade com os registros existentes e recuperação. Quem revisa deve conseguir distinguir o que foi conferido do que ainda precisa de validação. As autorizações para testes, instalação e publicação seguem as [orientações do repositório](../../AGENTS.md).

**Trabalho com IA.** Ao delegar uma tarefa ao agente, indicar a decisão de origem, a SPEC ou o documento a revisar, o escopo de edição e o resultado esperado. O agente prepara o trabalho e identifica dúvidas. As decisões pedagógicas e a aceitação da entrega cabem às pessoas indicadas acima. Reutilizar as [skills locais](../../skills/) quando a atividade corresponder ao seu propósito. Ao revisar uma skill, registrar o motivo e conferir com um exemplo representativo se ela produz o resultado esperado dentro das permissões do projeto.

**Quando a operação mudar.** Uma futura integração de e-mail, serviço compartilhado ou recurso de IA terá riscos próprios. Na fatia correspondente, identificar os dados enviados, finalidade, acesso, retenção, dependências e responsável por falhas. Planejar custo, monitoramento, resposta a incidentes e recuperação para a forma de publicação escolhida. Para IA integrada ao produto, acrescentar modelo e versão, instruções, casos de avaliação, revisão humana e comportamento em caso de indisponibilidade. Essas escolhas acompanham a proposta do recurso e sua avaliação de viabilidade.

## Limites desta primeira entrega

O inventário é parcial e baseado em leitura estática. Não houve testes, inspeção visual ou mudança no aplicativo. Não criar uma `src` vazia como se já fosse fonte oficial; defini-la quando o plano de migração estiver acordado. A documentação histórica permanece preservada.

## Conclusão da fase de documentação

Concluir esta revisão quando o recorte tiver sido validado, as jornadas principais tiverem responsáveis e desfechos conferidos, e cada pendência indicar impacto, fonte e responsável pela decisão. As justificativas de tecnologia e arquitetura vêm a seguir. Especificações, tarefas e implementação pertencem às etapas posteriores.
