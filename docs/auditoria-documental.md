# Auditoria documental do Castilho Gestão Escolar

**Atualização da Etapa C · 17/12/2026.** O [controle dos 22 achados](#8-controle-dos-22-achados) apresenta a situação atual. As seções 1 a 7 preservam o diagnóstico e as recomendações anteriores ao saneamento. Os números da leitura inicial não são um segundo conjunto de pendências.

**17/12/2026 · Parecer para revisão do produto.** A documentação permite discutir as jornadas com a escola. Ainda faltam conciliar a autoridade das fontes, delimitar a primeira entrega e revisar os caminhos alternativos. A escolha da stack, as justificativas arquiteturais, as especificações e a implementação continuam em etapas posteriores.

## 1. Escopo e método

O levantamento inicial abrangeu 39 arquivos Markdown existentes no início da auditoria, sendo 31 em docs, quatro guias na raiz e quatro skills. O documento atual ficou fora dessa contagem. A análise estrutural cobriu o conjunto. A leitura de conteúdo concentrou-se nos pontos de conflito, nos cinco percursos escolares, nas referências cruzadas e nas regras com efeito sobre dados, permissões e resultados. A auditoria não certifica cada regra, o funcionamento do software, a conformidade legal ou o regimento de uma instituição.

| Conferência inicial | Evidência e limite |
| --- | --- |
| Referências | 266 ocorrências de links Markdown locais para arquivos .md, das quais 142 com âncora. Nenhum destino ausente segundo a conferência textual de títulos. O método exclui links externos, caminhos em texto simples e destinos de outros formatos. |
| Estrutura | Oito seções principais nas decisões, 34 itens numerados na revisão, 26 perguntas no PPP e 12 grupos que cobrem F01 a F55. Nenhuma duplicação de título normalizado no mesmo arquivo ou quebra de largura nas tabelas delimitadas por barras detectada na leitura inicial. |
| Histórico | Seis dos sete documentos de origem do pacote v0.2 coincidem integralmente com o consolidado após ajuste de títulos e quebras de linha. No documento 04, onze linhas não vazias não constam integralmente na cópia. Esse número mede diferenças textuais, não onze decisões. |
| Preservação | Dos 39 arquivos, 17 eram rastreados pelo Git e 22 estavam fora do índice, incluindo 17 em docs, quatro skills e AGENTS.md. Havia mudanças locais nos documentos 03 e 04 e no consolidado. O conteúdo do diretório local não pode ser presumido recuperável a partir de um clone. |

Foram consultados os documentos locais e a regra de composição em scripts/build-project-docs.py. Não houve execução do gerador, testes, leitura de dados escolares, alteração de código, publicação ou operação de escrita no Git. Os apontamentos abaixo descrevem a situação anterior aos ajustes de orientação registrados ao final.

## 2. Autoridade das fontes

| Pergunta | Onde consultar primeiro | Limite |
| --- | --- | --- |
| Qual é o objetivo do produto e quem decide? | [Constituição](constitution.md) e [plano](planos/plano-inicial.md#etapas) | A constituição é rascunho. O plano registra a ordem de revisão vigente. A lista P1 ainda é proposta. |
| Que comportamento foi aceito? | [Decisões pedagógicas](decisoes-pedagogicas.md) | Conferir o estado do trecho. Uma sugestão ou regra opcional não vira obrigação pela localização no arquivo. |
| O que depende da instituição? | [Cruzamento com o PPP](ppp-cruzamento-e-horarios.md) e documentos da escola | O roteiro é uma pauta de validação. Não equivale ao PPP, regimento ou anuência da escola. |
| O que ainda precisa de decisão? | [Revisão de lacunas](revisao-lacunas-pedagogicas.md) e este registro | Nas linhas que misturam confirmação e proposta, distinguir cada afirmação e confrontar com a decisão mais recente. |
| Como o trabalho acontece? | [Jornadas e fluxogramas](jornadas/jornadas-iniciais.md), [responsabilidades](projeto/04-areas-fluxos-e-responsabilidades.md#demandas-por-perfil) e [mapa](design/navegacao-modulos.md) | A jornada explica o trabalho. O mapa sugere agrupamentos. Nenhum dos dois aprova uma regra nova. |
| O que ajuda a equipe escolar? | [Guia de apoio](guia-apoio-pedagogico.md) | Fichas, exemplos e roteiros são recursos de formação. Exigir um campo, prazo ou encaminhamento depende de decisão própria. |
| O que veio da aplicação anterior? | [Base v0.1](specs/gestao-academica.md), [pacote v0.2](projeto/README.md), entregas E1–E3 e inventários | Fontes de ideias. Há atualizações recentes no documento 04. A evidência histórica não comprova capacidade do produto novo. |

Se houver divergência, registrar as duas origens, o impacto e o responsável pela decisão. A data do arquivo sozinha não resolve o conflito. Não transformar silêncio da escola em aprovação.

## 3. Registro de achados

Os códigos AUD identificam achados desta revisão. A ordem indica quando resolver o problema e independe das prioridades de funcionalidades P1, P2 e P3. As recomendações ainda não aprovadas permanecem propostas.

### Antes de consolidar a base geral

| ID | Evidência e risco | Encaminhamento e responsável |
| --- | --- | --- |
| AUD-01 | O [ADR-01 histórico](projeto/07-decisoes-e-rastreabilidade.md#registro-de-decisões-arquiteturais-e-de-produto) marca a evolução do aplicativo como confirmada. A [constituição, §1](constitution.md#1-objetivo-e-contexto), o DOC-06 e a [arquitetura, §6](architecture.md#6-fatias-de-evolução-propostas) ainda sugerem preservar recursos ou extrair código. A direção atual é aproveitar ideias. | Direção do produto já esclarecida. Separar referência histórica, preservação dos arquivos e eventual importação futura. A equipe documental deve marcar os roteiros anteriores como históricos. |
| AUD-02 | O [plano](planos/plano-inicial.md#etapas) põe a revisão antes da escolha técnica. O [quadro DOC-01 a DOC-08](especificacoes/tasks/README.md) permite especificar navegação sem revisar a escolha técnica. O encerramento do plano exige tarefas para concluir uma etapa anterior às próprias tarefas. | Governança deve usar uma sequência única. A presente revisão termina com lacunas, fontes e fluxos identificados. Tarefas são posteriores à aprovação das especificações. |
| AUD-03 | O [consolidado v0.2](projeto/ESPECIFICACAO_COMPLETA.md) diverge da [fonte 04](projeto/04-areas-fluxos-e-responsabilidades.md). A leitura isolada pode omitir permissões, equipes e encaminhamentos recentes. | Consultar 04 diretamente. Preservar a cópia local alterada. O mantenedor deve comparar as mudanças exclusivas do consolidado antes de autorizar nova geração. Não editar a cópia manualmente. |
| AUD-04 | A [constituição, §§2–3](constitution.md#2-glossário) chama o responsável pelo produto de proprietário. Nas [decisões sobre acesso](decisoes-pedagogicas.md#hierarquia-de-acesso-por-função-e-setor), proprietário ou mantenedor é um papel institucional. A mesma palavra pode atribuir acesso escolar a quem decide o produto. | Usar responsável pelo produto, mantenedor, direção e operador histórico como termos distintos. Confirmar o alcance entre unidades e quem substitui a direção. Responsáveis pelo produto e pela instituição. |
| AUD-05 | O glossário equipara matrícula ao vínculo com turma. As [regras de matrícula](decisoes-pedagogicas.md#número-de-matrícula-do-aluno) distinguem pessoa, vínculo, número, enturmação e chamada. A reserva não gera matrícula. | Separar esses conceitos na revisão do glossário. Secretaria deve percorrer rematrícula, remanejamento e retorno após saída. Confirmar o início da vigência da turma. |
| AUD-06 | D2 permanece aberto. O plano sugere ensino médio em uma unidade e operação interna. A visão inclui várias instituições, ensino fundamental, portais e financeiro. A divisão por funções coloca contatos e orientações em P1 e a ficha completa em P2. | Daniel define segmento, duração do piloto e quais operações dependem de acesso familiar. Distinguir o produto completo do piloto. Uma referência a portal não basta para antecipá-lo. |
| AUD-07 | O arquivo de decisões tinha 1.333 linhas e uma linha de retomada com 9.901 caracteres. Os §§4 e 6 misturam cadastro, emissão, avaliação, saúde, pessoas e atendimento. O índice por blocos cobre 25–33. | Navegar por assunto com âncoras. Separar a retomada curta do histórico acumulado. Vincular os blocos anteriores somente quando houver evidência da correspondência. Não reconstruir aprovações a partir de respostas isoladas. |
| AUD-08 | Existem decisões críticas em arquivos locais fora do Git. Também há arquivos históricos rastreados com edições locais. | O mantenedor deve revisar quais documentos entram na versão de referência e garantir uma cópia recuperável. Nenhum arquivo foi adicionado ao Git nesta auditoria. |

### Antes de validar as jornadas com a escola

| ID | Evidência e risco | Encaminhamento e responsável |
| --- | --- | --- |
| AUD-09 | [Constituição D1 e D5](constitution.md#7-decisões-em-aberto) e a conclusão da revisão de lacunas mantêm temas amplos em aberto. Há decisões posteriores sobre perfis, chamada, transferências e períodos. A constituição ainda cita períodos mensais como possibilidade. | Produto separa opção aprovada, configuração concreta e proposta. Bimestres, trimestres e semestres estão contemplados. Período mensal permanece hipótese. |
| AUD-10 | A primeira jornada cobre anuência. Falta percorrer o acesso do professor, a troca de função, o vínculo temporário e a mudança de instituição. A área visual antiga não serve como modelo de autorização. | Direção e coordenação devem verificar uma pessoa com dois cargos e um substituto no dia seguinte ao fim da autorização. Distinguir função, vínculo, vigência e escola. |
| AUD-11 | Na jornada 2, o ramo de regularização retorna à conferência, mas a manutenção de matrícula com pendência só aparece em texto. Q23 e R7.1 tratam a movimentação. | Secretaria confere os caminhos de pendência impeditiva e permitida. Acrescentar na revisão do esboço a transferência de entrada, a data de corte, a preservação do histórico e a mudança de turma. |
| AUD-12 | A jornada 3 reduz confirmação a uma pergunta única. A escola permite vários horários, frequência parcial, chamada posterior e justificativa por intervalo. Uma lista aberta não comprova presença. | Professor e secretaria devem percorrer horários descontínuos, uma aula cancelada, um atestado que cruza dias e uma chamada lançada depois. Verificar o responsável por cada pendência e a intervenção da coordenação. |
| AUD-13 | O requisito histórico de [NC igual a zero](projeto/02-requisitos-funcionais.md) diverge do [tratamento de ausência em análise](decisoes-pedagogicas.md#3-ausência-justificativa-e-segunda-chamada). A revisão R2.3 distingue a cobrança da prova da pendência de cada aluno. | A coordenação deve revisar separadamente zero lançado, ausência informada, justificativa pendente, N/C considerado injustificado e resultado final. Só analisar conversão histórica se a importação entrar no escopo. |
| AUD-14 | A jornada 4 concentra composição, segunda chamada e recuperação em poucos passos. [R4.2 a R4.4](revisao-lacunas-pedagogicas.md#4-notas-recuperação-transferência-e-inclusão) misturam opções, propostas e validação regimental. | Conferir avaliação composta, reposição única com pesos diferentes, nota qualitativa sem reposição, recuperação sem redução e períodos ainda incompletos. Produto e coordenação devem separar o que está decidido dos parâmetros locais. |
| AUD-15 | No desenho 5, a rota para boletim parcial passa pelo fechamento. A [publicação dos boletins](decisoes-pedagogicas.md#publicação-dos-boletins) permite publicar o parcial antes, com autorização da coordenação. [Notas](decisoes-pedagogicas.md#publicação-de-notas) e boletins têm liberações diferentes. | Separar fechamento, emissão e publicação. Conferir nota interna ainda não publicada e boletim publicado cuja correção aguarda republicação. Coordenação e secretaria. |
| AUD-16 | O período letivo, a janela de lançamentos e o encerramento anual têm efeitos diferentes. O desenho 5 não cobre a análise de frequência insuficiente, prova final, conselho, dependência e progressão. | Direção confirma se o piloto termina no primeiro boletim ou inclui o ano completo. No segundo caso, revisar a jornada anual antes de assumir cobertura integral. |
| AUD-17 | O [guia](guia-apoio-pedagogico.md#3-ficha-breve-de-observação-e-encaminhamento) oferece fichas e modelos. O produto prevê registros simplificados, plano completo, PEI e atendimento. Copiar todas as fichas para o sistema duplicaria trabalho. | Coordenação indica, por caso, a orientação útil, o único registro necessário e quem o recebe. Preservar o acionamento imediato em situações de risco. |
| AUD-18 | O [registro inicial do AEE](decisoes-pedagogicas.md#aee-e-orientações-aos-professores) menciona AT como acompanhante terapêutico. Essa interpretação da sigla não recebeu confirmação específica. O [PPP Q24](ppp-cruzamento-e-horarios.md#respostas-que-já-podemos-aproveitar) ainda pede definição institucional. | Confirmar o sentido de AT com a escola e distinguir acompanhante, serviço, plano e documento. Esclarecer o percurso de orientação quando não há laudo recebido. Não presumir exigência legal ou expor o diagnóstico na lista. |
| AUD-19 | A [ficha de saúde](decisoes-pedagogicas.md#cadastro-restrito-de-saúde-do-aluno) pode existir sem enfermaria. A conferência administrativa não dá leitura clínica. A validação de uma atualização quando não há profissional autorizado ainda precisa de destino explícito. | Gestão indica quem recebe a pendência e o que cada equipe pode ver enquanto aguarda. Manter contatos, emergência e registro posterior independentes. |

### Antes da decisão técnica ou implantação

| ID | Evidência e risco | Encaminhamento e responsável |
| --- | --- | --- |
| AUD-20 | O [PPP](ppp-cruzamento-e-horarios.md#lacunas-do-ppp-que-ultrapassam-o-anexo-de-regras) distingue parâmetros do produto e material da instituição. Falta evidência da validação da unidade piloto, da matriz, do calendário real, da vigência documental e das alçadas. | Escola fornece a referência vigente e identifica unidade, oferta, ano, responsável, aprovação e exceções. Não tratar exemplos do roteiro como norma aplicável. |
| AUD-21 | Notas, laudos, pareceres, registros de circulação e documentos emitidos têm finalidades diferentes. A política por classe documental permanece em aberto em Q26, D3 e D4. | Gestão, responsáveis pelos dados e assessoria competente conferem finalidade, acesso, exportação, guarda, correção e descarte. A auditoria não define prazos legais. |
| AUD-22 | A modularidade está registrada, mas as decisões A1–A8 continuam propostas ou abertas. Não há cenário de volume, concorrência, dispositivos, conectividade, acessibilidade ou custo do piloto validado. | Após revisar as jornadas, levantar restrições observáveis com a escola. Só então comparar alternativas e justificar escolhas. Não converter preferências históricas em requisitos. |

## 4. Numeração e rastreabilidade

Adotar prefixos de origem nas referências cruzadas. São aliases de leitura propostos nesta auditoria. Os arquivos e os identificadores originais permanecem no lugar. Usar o link do título junto ao código, porque números de linha mudam com a edição.

| Referência de leitura | Origem e resultado da conferência |
| --- | --- |
| PED-01 a PED-08 | Seções 1 a 8 de [decisões pedagógicas](decisoes-pedagogicas.md). No PPP, D4 é a seção 4 deste documento. |
| CON-D1 a CON-D5 | Questões da [constituição](constitution.md#7-decisões-em-aberto). CON-D4 refere-se a privacidade, não à composição de notas. |
| LAC-1.1 a LAC-7.4 | [Revisão pedagógica](revisao-lacunas-pedagogicas.md). Os sete grupos contêm respectivamente 4, 5, 4, 6, 3, 8 e 4 itens. O PPP usa R antes do número. |
| PPP-Q01 a PPP-Q26 | [Perguntas institucionais](ppp-cruzamento-e-horarios.md#respostas-que-já-podemos-aproveitar). PPP-Q02 significa identidade pedagógica. O segundo roteiro tem grupos A a G, distintos das decisões técnicas. |
| LEG-Q01 a LEG-Q12 e LEG-ADR-01 a LEG-ADR-11 | [Questões e decisões históricas](projeto/07-decisoes-e-rastreabilidade.md). LEG-Q02 significa frequência individual. As confirmações históricas valem para o contexto em que foram registradas. |
| AD-D01 a AD-D50 | [Adendo](decisoes-pedagogicas.md#triagem-do-adendo-d01d50). Há 32 códigos referenciados individualmente ou em intervalos específicos. A faixa geral do título não demonstra cobertura item a item. |
| INV-F01 a INV-F55 | [Inventário externo](decisoes-pedagogicas.md#8-inventário-externo-para-discussão-de-escopo). Há cobertura por faixa. A classificação em cinco grupos do plano não identifica o destino individual de cada função. |
| ARQ-A1 a ARQ-A8 | [Questões de arquitetura](architecture.md#5-decisões-em-aberto). A7 e A8 estão no complemento da seção 7. Manter como questões futuras até a revisão das jornadas. |
| J01 a J05 | Cinco [esboços de jornadas](jornadas/jornadas-iniciais.md). Os identificadores nesta matriz indicam a ordem atual. Não representam entregas aprovadas. |
| DOC-01 a DOC-08, E1 a E3 e blocos da conversa | DOC identifica a fila documental anterior. E identifica entregas do aplicativo anterior. Os blocos numeram conversas. Não usar o número de um bloco para inferir o número de uma tarefa ou de uma versão. |

**Cobertura a recuperar.** Na triagem AD, não há remissão individual ou por faixa específica a D14–D16, D18, D21–D25, D27–D29, D31–D34, D45 e D50. Isso soma 18 códigos. D49 aparece na regra de fechamento e entre ampliações dependentes de decisão. Separar a parte confirmada da ampliação após localizar o adendo original. A falta de referência não comprova ausência da regra. O dever 76 do guia de 101 deveres é outra pendência de fonte, já identificada em PED-01. Não confundir deveres com códigos do adendo.

**Modelo mínimo para registrar uma mudança.** Manter, junto à regra original, identificador, assunto, trecho de origem, estado, data da decisão, responsável, alcance, jornada relacionada e regra anterior alterada. Para itens mistos, separar as afirmações. Uma escolha configurável pode estar aprovada no produto e continuar sem valor definido na escola. Aprovação de produto, validação institucional e comprovação de execução são três evidências diferentes.

## 5. Matriz das jornadas principais

Os pontos de revisão abaixo são perguntas de trabalho. A referência a um perfil identifica quem conhece o processo. O quadro não amplia permissões.

| Jornada | Decisão e revisão | PPP | Caso para percorrer com a equipe | Achados |
| --- | --- | --- | --- | --- |
| J01 · Planejamento e anuência | [PED-01](decisoes-pedagogicas.md#1-quem-configura-quem-aprova-e-quando), LAC-1.1 e 1.2 | Q03–Q06, Q09 | Direção e coordenação copiam regras do ano anterior. Chega a primeira avaliação sem confirmação. Quem recebe o alerta, quem aprova e o que permanece disponível? | 04, 09, 10 |
| J02 · Matrícula e turma | [PED-04](decisoes-pedagogicas.md#matrícula-e-documentação-escolar), LAC-4.5, 6.4 e 7.1 | Q23, Q24, Q26 | Secretaria recebe aluno transferido com pendência documental permitida. Conferir número, vigência, histórico de origem e acesso da nova turma às orientações. | 05, 06, 11, 18 |
| J03 · Aula e chamada | [PED-06](decisoes-pedagogicas.md#aulas-previstas-e-regularização-da-chamada), LAC-6.1 a 6.3 e 5.3 | Q06, Q08, Q21–Q22 | Professor usa o primeiro e o quarto horários. A secretaria confirma saída antecipada. Chega justificativa cobrindo três dias. Quem regulariza uma aula sem chamada? | 10, 12 |
| J04 · Avaliação e ausência | [PED-02](decisoes-pedagogicas.md#calendário-de-provas-e-pendências), [PED-03](decisoes-pedagogicas.md#3-ausência-justificativa-e-segunda-chamada), PED-04 e PED-05, LAC-2.3, 3.1–3.4 e 4.1–4.4 | Q10–Q18 | Um aluno comparece e recebe zero. Outro falta à prova obrigatória de uma avaliação composta. Conferir cobrança de prova, análise, opção de reposição e média individual. | 13, 14 |
| J05 · Fechamento e boletim | [PED-01](decisoes-pedagogicas.md#fechamento-oficial-do-período), [PED-04](decisoes-pedagogicas.md#emissão-e-atualização-dos-boletins), LAC-1.3, 1.4, 7.3 e 7.4 | Q09, Q19–Q21, Q26 | Coordenação autoriza um parcial antes do fechamento. Depois há correção de nota publicada. Conferir o que a família vê até a republicação e o que continua pendente. | 15, 16, 21 |

**Fronteiras dos cinco esboços.** Cobrir identidade e troca de função transversalmente. Revisar o planejamento anual e a estrutura acadêmica antes da primeira turma. Tratar transferência, inclusão, substituição e retificação como variações dos percursos existentes. Desenhar uma jornada anual separada se o escopo incluir conclusão e progressão. Uma rotina de cuidado emergencial merece revisão própria quando entrar no escopo, sem depender de uma matrícula ou de atendimento administrativo prévio.

## 6. Organização recomendada

| Local | Conteúdo recomendado | Evitar |
| --- | --- | --- |
| [Índice geral](README.md) | Ponto de entrada, data, foco da revisão e links por assunto | Usar o consolidado histórico como índice do novo produto |
| [Constituição](constitution.md) | Objetivo, atores, glossário, limites do produto e do piloto, necessidades de qualidade | Duplicar o catálogo de decisões ou declarar o recorte aprovado |
| [Decisões](decisoes-pedagogicas.md) | Fonte das regras aceitas com referências às opções da instituição | Repetir cada alteração no parágrafo inicial |
| [PPP](ppp-cruzamento-e-horarios.md) e [lacunas](revisao-lacunas-pedagogicas.md) | Parâmetros da escola, evidência necessária e divergências ainda abertas | Exigir que a escola aprove novamente uma capacidade do produto |
| [Guia de apoio](guia-apoio-pedagogico.md) | Material facultativo, com público, finalidade e revisão editorial próprios | Transformar roteiro de reflexão em exigência de software |
| [Jornadas](jornadas/jornadas-iniciais.md) e [design](design/navegacao-modulos.md) | Trabalho das pessoas e hipóteses de navegação, respectivamente | Fazer cada módulo gerar uma jornada ou antecipar telas definitivas |
| [Plano](planos/plano-inicial.md), [critérios de qualidade](quality-gates.md) e [fluxo SDD](../skills/sdd-fluxo/SKILL.md) | Ordem, decisões de passagem, evidências e responsável por revisão | Duplicar a ordem em planos independentes |
| [Projeto v0.2](projeto/README.md), [base v0.1](specs/gestao-academica.md), entregas e operação local | Referência histórica preservada. O documento 04 contém também material corrente identificado | Renomear ou regenerar arquivos com alterações locais sem conciliação |

**Estrutura proposta para a futura base geral.** Aproveitar a constituição como síntese de objetivo, públicos e cenários. Em seguida, delimitar escolas e ofertas, conceitos e vínculos, responsabilidades, regras configuráveis, jornadas, dados restritos, requisitos de qualidade, escopo da primeira entrega, exclusões e questões em aberto. Referenciar o detalhe por assunto. Uma nova cópia de todas as regras faria a equipe manter três versões do mesmo conteúdo.

**Separação futura do documento principal.** Se a edição por assunto se tornar necessária, começar com um índice de equivalência entre as oito seções atuais e os temas governança, secretaria, ensino, avaliação, acompanhamento e documentação. Manter os identificadores e os links antigos até conferir todos os destinos. Não reordenar a documentação histórica em massa.

## 7. Resultado e ordem de retomada

| Situação em 17/12/2026 | Evidência ou trabalho restante |
| --- | --- |
| Orientação de leitura corrigida · AUD-01 e AUD-02 | Índices, constituição, plano, arquitetura, PPP e quadro DOC assinalam a sequência vigente. A [matriz funcional anterior](projeto/04-areas-fluxos-e-responsabilidades.md#matriz-funcional-para-a-fase-de-usuários) continua como evidência histórica. Sua coluna Proprietário não deve ser usada para conceder acesso. |
| Retomada reorganizada · AUD-07 | Resumo anterior preservado no fim das decisões. O início aponta para os temas e a revisão atual. A recuperação dos blocos antigos permanece condicionada às fontes. |
| Divergência sinalizada · AUD-03 e AUD-08 | O aviso está no índice do pacote histórico. Permanecem pendentes a conciliação das versões e o controle de versão dos arquivos locais. |
| A revisar · AUD-04 a AUD-06 e AUD-09 a AUD-22 | A matriz J01–J05 orienta a validação. As hipóteses, regras pedagógicas, permissões e desenhos não foram alterados para eliminar artificialmente as divergências. |

1. **Nesta auditoria.** Foram registradas as fontes, as divergências e as cinco jornadas. O índice e as notas de contexto passam a identificar a ordem vigente. As decisões da escola, os arquivos históricos e os cinco desenhos continuam disponíveis para comparação.
2. **Próxima revisão de produto.** Resolver com Daniel a duração do piloto, o papel dos portais e o alcance de unidades e funções. A primeira decisão muda a necessidade de uma jornada anual. A segunda muda como a família recebe os documentos. A terceira muda os repasses entre profissionais.
3. **Revisão documental e escolar.** Confrontar o glossário e a matriz de permissões com os casos J01–J05. Anotar cada conclusão e sua fonte. Obter o adendo original antes de declarar cobertura integral. Rever um fluxo de cada vez, começando pelas dependências e pelo boletim parcial.
4. **Condição de saída.** Há um responsável, uma regra de referência e um desfecho para cada exceção do recorte escolhido. Propostas pendentes têm responsável e impacto conhecidos. O material auxiliar está separado das obrigações. Só depois discutir tecnologia e justificar a arquitetura. A revisão técnica precede qualquer nova especificação.

## 8. Controle dos 22 achados

**Etapa C · 17/12/2026.** Onze resolvidos documentalmente, oito parciais e três abertos. A Etapa B terminou com onze resolvidos, cinco parciais e seis abertos. Ao fim da Etapa A eram seis resolvidos, seis parciais e dez abertos. Resolvido indica que a incoerência documental foi corrigida. Parcial identifica o que ainda exige fonte, decisão ou validação. Aberto não significa que a regra precise ser inventada. Algumas linhas aguardam apenas a revisão da jornada em contexto.

| ID | Estado | Evidência e próxima ação |
| --- | --- | --- |
| AUD-01 | Resolvido | [Plano vigente](planos/plano-inicial.md#etapas), constituição e cabeçalho dos ADRs distinguem ideias do aplicativo anterior e preservação dos dados. |
| AUD-02 | Resolvido | A ordem de revisão está identificada no plano, na skill de fluxo e no quadro DOC. A fila antiga de migração não rege o novo produto. |
| AUD-03 | Resolvido | [Pacote v0.2](projeto/README.md) recomposto a partir das sete fontes e comparado integralmente. Registro de conciliação abaixo. |
| AUD-04 | Resolvido | A Etapa B confirmou os papéis de mantenedor e direção e a exigência de delegação expressa para substituições. As atribuições nominais seguem em AUD-20. |
| AUD-05 | Resolvido | O glossário, o [modelo histórico](projeto/03-modelo-de-dados.md#identidade-e-escopo) e as [regras de matrícula](decisoes-pedagogicas.md#número-de-matrícula-do-aluno) distinguem pessoa, matrícula institucional, número, enturmação e chamada. A validação do percurso fica em AUD-11. |
| AUD-06 | Resolvido | CON-D2 aprovado. Gestão acadêmica interna primeiro, validação inicial no ensino médio e progressão por período ao longo do ano. |
| AUD-07 | Parcial | [Índice](README.md#atalhos-para-as-decisões-dos-blocos-12-a-33) cobre os blocos 12–33 identificáveis. O sumário por assunto permanece disponível. Faltam evidências para numerar os anteriores e recuperar as lacunas de origem do adendo. |
| AUD-08 | Parcial | Cópia local anterior ao saneamento conferida. Permanecem pendentes controle de versão e cópia independente. Não houve inclusão no Git. |
| AUD-09 | Parcial | CON-D1 e CON-D5, as [doze questões históricas](revisao-lacunas-pedagogicas.md#conciliação-das-questões-históricas) e o PPP distinguem capacidades aprovadas e configuração local. Falta validar o anexo da escola. |
| AUD-10 | Parcial | J01 cobre troca de função, login por instituição e expiração do substituto. A direção valida os delegados e o alcance local. |
| AUD-11 | Parcial | J02 distingue documentação impeditiva e admitida, transferência e mudança de turma. A secretaria confirma critérios e vigência. |
| AUD-12 | Parcial | J03 inclui faltas por horário, saída antecipada, chamada tardia e justificativa por período. Conferir a atribuição por turno. |
| AUD-13 | Resolvido | [Conciliação do NC](revisao-lacunas-pedagogicas.md#conciliação-das-questões-históricas) separa ausência pendente, nota zero e convenção antiga. Conversão só se houver decisão de importar. |
| AUD-14 | Parcial | J04 cruza avaliação composta, reposição, recuperação e média parcial ponderada. A coordenação confere os parâmetros e as exceções. |
| AUD-15 | Resolvido | J05 diferencia conferência interna, emissão e entrega. A publicação de todas as notas é pré-requisito da liberação do definitivo à família. O parcial mantém a regra própria. |
| AUD-16 | Parcial | J06 representa frequência, final, conselho e progressão. Conferir com o regimento da escola antes de validar. |
| AUD-17 | Resolvido | [Guia](guia-apoio-pedagogico.md#uso-do-guia-e-limites-do-registro) direciona para o registro apropriado e preserva o uso facultativo dos materiais de formação. |
| AUD-18 | Resolvido | AT confirmado como acompanhante terapêutico. Observações escolares anteriores ao laudo permanecem separadas das orientações formais. |
| AUD-19 | Resolvido | Direção indica o responsável administrativo pela documentação. Apenas profissionais habilitados fazem avaliação clínica. A identificação dos responsáveis locais integra AUD-20. |
| AUD-20 | Aberto | Instituição apresenta PPP, regimento, grade e alçadas vigentes para validação. |
| AUD-21 | Aberto | Instituição e responsáveis pelos dados definem guarda, acesso e descarte por classe de registro. |
| AUD-22 | Aberto | Após a revisão dos percursos, levantar volumes, conectividade, dispositivos, custos e necessidades de operação. A stack permanece em aberto. |

### Conciliação e preservação

Antes da edição, a cópia local `resguardo-documental-2026-12-17-antes-etapa-A.zip` reuniu os 40 arquivos Markdown então existentes na raiz, em docs e em skills. Cada entrada foi comparada com seu original por SHA-256. Esse arquivo permite consultar a versão anterior na mesma máquina. Não contém a versão saneada, dados de aplicação ou histórico do Git.

A divergência inicial estava na fonte 04. Os seis trechos exclusivos da cópia antiga tratavam do estado de aprovação, de quatro perfis e da distribuição de trabalho. Foram confrontados com a matriz vigente. As atribuições da coordenação pedagógica, psicopedagogia, secretaria e professor permanecem representadas. A orientação de distribuição foi conciliada com o recebimento, a devolução justificada e o encerramento. O estado anterior de proposta cedeu às aprovações documentadas. A nota terminológica de 03 e o contexto histórico de 07 entraram na mesma geração.

O lançador Python não encontrou um interpretador. A montagem foi reproduzida em PowerShell, preservando o cabeçalho da edição e a ordem das sete fontes, com rebaixamento de um nível nos títulos. A comparação após a gravação incluiu o texto completo e a ordem das seções, normalizando quebras de linha. O gerador original continua intacto.

### Convenção aplicada

As referências entre documentos adotam o prefixo de origem definido na seção 4. O PPP usa PPP-Q, PED e LAC. A conciliação de questões usa LEG-Q. Os códigos originais continuam disponíveis nas fontes. O [quadro AD](decisoes-pedagogicas.md#triagem-do-adendo-d01d50) distingue agrupamentos, ampliações propostas, o caso misto D49 e os 18 códigos sem remissão. A fonte do dever 76 continua ausente. Não foi atribuído conteúdo por suposição.

## 9. Pauta de decisões

**Etapa B · Sete recomendações aprovadas em 17/12/2026.** O complemento de prioridade concentra a primeira entrega na gestão acadêmica interna. As demais funcionalidades continuam no escopo geral.

| Tema | Decisão de produto | Referência |
| --- | --- | --- |
| 1. Público | Ensino fundamental e médio. A validação começa pelo ensino médio. | [CON-D2](constitution.md#7-decisões-em-aberto) |
| 2. Duração | Planejar o ano completo, com entregas incrementais por período. | [Plano de entregas](planos/plano-inicial.md#prioridades-de-entrega) |
| 3. Portais e prioridade | A equipe da escola registra aulas, frequência e notas, confere as médias calculadas e emite boletins. Os demais documentos entram progressivamente. Portais do aluno e dos responsáveis e financeiro ficam para depois da operação básica. | [Percurso essencial](planos/plano-inicial.md#p1--percurso-essencial) |
| 4. Autoridade | O mantenedor administra suas instituições e designa gestores. A direção administra sua escola. A substituição exige delegação expressa. | [PED-01](decisoes-pedagogicas.md#hierarquia-de-acesso-por-função-e-setor) |
| 5. Boletim | A equipe pode conferir internamente as notas. O definitivo só pode ser liberado à família depois da publicação de todas as notas que o compõem. | [PED-04](decisoes-pedagogicas.md#emissão-e-atualização-dos-boletins) |
| 6. Inclusão | AT significa acompanhante terapêutico. O professor pode registrar observações pedagógicas antes do laudo e distingui-las das orientações formais externas. | [AEE](decisoes-pedagogicas.md#aee-e-orientações-aos-professores) |
| 7. Saúde | Na ausência de enfermaria, a direção designa um responsável pela documentação. A avaliação clínica é reservada aos profissionais habilitados. | [Escolas sem enfermaria](decisoes-pedagogicas.md#escolas-sem-enfermaria-própria) |

**Retomada.** Prosseguir com a revisão das jornadas e dos fluxogramas, inclusive o encerramento anual. Os dados da unidade piloto, as atribuições nominais e a oferta efetiva de serviços são escolhas da instituição. A aprovação do escopo não equivale à aprovação das jornadas ou da arquitetura.

## 10. Revisão documental da Etapa C

Em 17/12/2026, os cinco desenhos anteriores foram revistos e o percurso anual foi incorporado. Os seis percursos incluem sete fluxogramas. J06 separa a apuração por disciplina da decisão sobre a passagem de ano. O quadro abaixo complementa a matriz histórica da seção 5.

| Jornada | Fonte e pontos de revisão | Responsabilidade |
| --- | --- | --- |
| [J06 · Consolidação anual](jornadas/jornadas-iniciais.md#6-consolidar-o-ano-e-registrar-a-progressão) | PED-04, LAC-4.2 a 4.4 e 7.2, PPP-Q17 a PPP-Q21. Conferir resultado parcial, final, frequência insuficiente, deliberação por disciplina e autorização de progressão parcial. AUD-14 e AUD-16. | O professor registra notas. A coordenação acompanha as pendências. A instância competente decide. A coordenação ou a secretaria designada registra a decisão. |

A próxima evidência é a [validação dos casos com a escola](jornadas/jornadas-iniciais.md#pontos-para-validação-com-a-escola). O endereço do repositório foi conferido na configuração local. Isso não comprova publicação dos documentos nem altera AUD-08.
