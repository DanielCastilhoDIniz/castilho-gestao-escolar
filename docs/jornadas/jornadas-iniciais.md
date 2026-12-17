# Jornadas iniciais

## Percurso escolar em revisão

Etapa C · 17/12/2026. Revisão documental de seis percursos, ainda sujeitos à validação da escola. J01 e J02 preparam a operação. J03, J04 e J05 descrevem o ciclo da aula ao boletim. J06 reúne os resultados dos períodos e acompanha a passagem de ano. A primeira validação acompanha uma turma do ensino médio ao longo de um período, da aula ao boletim. O planejamento contempla o ano completo. A equipe escolar opera sem depender dos portais ou do financeiro. As setas indicam decisões, responsabilidades e retornos entre pessoas. Os percursos podem ocorrer em paralelo. A ordem das telas e a tecnologia ficam em aberto.

### 1. Planejar o ano e autorizar os lançamentos

A direção atribui funções. A coordenação prepara calendário, horários, avaliações, critérios e responsáveis pela chamada. Pode reaproveitar as regras anteriores. A anuência precisa ser renovada a cada ano.

**Autoridade e troca de função.** O mantenedor designa os gestores das unidades autorizadas. A direção administra a escola. Sua substituição depende de delegação expressa. Quem leciona e coordena na mesma escola utiliza uma conta e atua na função correspondente à ação. Na outra instituição, utiliza o login próprio daquela instituição. Trocar de função não transfere o acesso de uma escola para outra.

**Exceção para conferência.** O professor substituto atua nas turmas, disciplinas, operações e datas delegadas. Ao terminar a substituição, preservam-se a autoria dos registros e os demais vínculos válidos. Um ajuste no período encerrado segue as regras de correção pela coordenação. [Perfis](../decisoes-pedagogicas.md#conta-por-instituição-e-múltiplas-funções) e [substituição](../decisoes-pedagogicas.md#professor-substituto).

```mermaid
flowchart TD
  A[Direção atribui funções] --> B[Coordenação prepara e revisa o planejamento]
  B --> C{Há anuência anual da direção?}
  C -->|Sim| D[Professor pode lançar notas no período aberto]
  C -->|Ainda não| E[Aulas e chamadas continuam. Notas aguardam]
  E --> F{Chegou a primeira avaliação?}
  F -->|Sim| G[Alerta crítico à direção e à coordenação]
  G --> C
  F -->|Não| H[Coordenação acompanha a confirmação]
  H --> C
```

**Revisão.** A ausência de anuência afeta o lançamento de notas. O diário continua disponível. Conferir na escola quem formaliza a confirmação. [Decisões, seção 1](../decisoes-pedagogicas.md#1-quem-configura-quem-aprova-e-quando).

### 2. Matricular e incluir o aluno na turma

A secretaria verifica o vínculo e a documentação. A matrícula efetiva e a enturmação são momentos distintos. A equipe pedagógica comunica aos docentes autorizados as orientações aplicáveis ao aluno.

```mermaid
flowchart TD
  A[Secretaria confere cadastro e documentos] --> B{Pode efetivar conforme as regras da escola?}
  B -->|Ainda não| C[Solicitar regularização à família]
  C --> A
  B -->|Sim| D{Vínculo contínuo?}
  D -->|Sim| E[Manter matrícula na rematrícula]
  D -->|Não| F[Gerar matrícula na efetivação]
  E --> G[Secretaria enturma o aluno]
  F --> G
  G --> H[Aluno integra a turma a partir da vigência]
  H -->|Transferência de entrada| T[Coordenação incorpora histórico e confere datas sem sobreposição]
  G -->|Se houver documento pendente admitido| I[Secretaria acompanha o prazo de regularização]
```

**Revisão J02.** Na primeira entrega, a secretaria recebe e confere os dados sem depender do portal. A reserva não gera matrícula. Uma pendência impeditiva volta à família para regularização. Se a escola admitir efetivação com pendência, a secretaria acompanha os documentos e os prazos sem retirar o aluno da turma.

- **Entrada por transferência.** A coordenação registra resultados, carga e presença da origem, com datas e equivalências. A chamada local começa na matrícula efetiva. Se a origem informa 180 horas presentes em 200 e a nova escola registra 45 em 50, o ano acumula 225 em 250, ou 90%. As ausências anteriores não são lançadas novamente.
- **Mudança interna.** Na mesma escola, série e ano, preservar matrícula, notas e frequência. As orientações vigentes acompanham o aluno. O novo professor consulta somente o que estiver autorizado a ver.
- **Saída e retorno.** Preservar o histórico da origem e as avaliações pendentes. Se o vínculo foi encerrado, o reingresso gera novo número institucional. A continuidade anual mantém o número anterior.

Fontes de J02 — [matrícula](../decisoes-pedagogicas.md#matrícula-e-documentação-escolar), [transferência](../decisoes-pedagogicas.md#notas-e-frequência-de-aluno-recebido-por-transferência) e [mudança de turma](../decisoes-pedagogicas.md#mudança-de-turma-na-mesma-série-e-ano-letivo).

### 3. Registrar aula e frequência

O professor identifica a turma e os horários previstos. Quem faz a chamada depende da atribuição da escola. Um único relato de aula pode cobrir horários distintos e cada horário conserva sua frequência.

```mermaid
flowchart TD
  A{A aula deste horário ocorreu?} -->|Não| B[Professor registra a alteração e o motivo]
  A -->|Sim| C[Professor registra horários e conteúdo]
  C --> D{Quem responde pela chamada?}
  D -->|Professor| E[Professor registra faltas por horário]
  D -->|Secretaria| F[Secretaria registra faltas e presenças parciais]
  E --> G{Chamada confirmada neste horário?}
  F --> G
  G -->|Não| H[Responsável regulariza a chamada pendente]
  H --> G
  G -->|Sim| I[Coordenação confere divergências e justificativas]
```

**Revisão.** Confirmar uma turma sem faltas difere de deixar a chamada aberta. Se o aluno sair após a segunda aula, a conferência mantém as presenças observadas. Uma justificativa não cria presença. [Diário e frequência](../decisoes-pedagogicas.md#6-planejamento-de-aulas-diário-e-andamento-por-turma).

**Conferência J03.** O professor registra o conteúdo do primeiro e do quarto horários. A secretaria, quando responsável pela chamada, registra que o aluno esteve no primeiro e saiu antes do quarto. Se a chamada do quarto estiver em aberto, esse horário continua pendente. O responsável regulariza o registro e a coordenação confere a divergência sem presumir ausência.

Um atestado de três dias justifica as faltas abrangidas, inclusive as lançadas depois. Mantém a presença no primeiro horário. Uma aula cancelada por mudança de calendário conserva a previsão e o motivo, sem chamada. Uma aula ministrada sem chamada impede o fechamento oficial até a regularização. [Regularização da chamada](../decisoes-pedagogicas.md#aulas-previstas-e-regularização-da-chamada).

### 4. Avaliar e tratar uma ausência

Com anuência anual e lançamentos abertos, o professor informa o resultado por aluno. A coordenação analisa as ausências. Reposição por ausência e recuperação por desempenho têm motivos distintos.

```mermaid
flowchart TD
  A{Há resultado da avaliação?} -->|Sim| B[Professor registra a nota, inclusive zero]
  A -->|Não| C[Professor informa o ocorrido ao fim do prazo]
  C --> D{Não compareceu?}
  D -->|Sim| E[Coordenação analisa justificativa e regra de reposição]
  E -->|Aguarda análise ou prazo vencido| P[Manter pendência até decisão da coordenação]
  P --> E
  D -->|Outro motivo| F[Acompanhar regularização]
  E -->|Análise concluída| G{Reposição autorizada?}
  G -->|Sim| R[Coordenação agenda a reposição]
  R --> S{Há resultado da reposição?}
  S -->|Sim| H[Professor registra o resultado]
  S -->|Não| X[Seguir o PPP e manter o resultado ausente até decisão]
  G -->|Não| I[Registrar decisão conforme regra da escola]
  B --> M{Há dados para calcular a média?}
  F -->|Após regularização| M
  I -->|Se houver resultado definido| M
  M -->|Sim| J[Calcular a média por disciplina e período]
  M -->|Não| Y[Identificar o resultado pendente]
  J --> K[Conferir a média e aplicar a regra de recuperação]
  H --> M
```

**Revisão.** O vencimento do prazo mantém o caso pendente. Na política que prevê zero por falta injustificada, esse resultado depende da decisão da coordenação após análise. O comportamento anterior de NC não determina essa decisão. [Justificativa e segunda chamada](../decisoes-pedagogicas.md#3-ausência-justificativa-e-segunda-chamada).

**Conferência J04.** A primeira nota efetiva da turma, inclusive zero, encerra a cobrança de envio daquela avaliação. A ausência de outro aluno segue em análise individual. O prazo vencido não produz nota automaticamente.

| Caso ilustrativo | Resultado a conferir com a coordenação |
| --- | --- |
| Prova de 7 e atividade de 3. O aluno obteve 2 na atividade e faltou à prova. | Se a escola preservar a atividade, uma reposição de 5 em 7 resulta em 7 de 10. Se a descartar, a reposição vale 10 por padrão ou até 7 conforme a opção anterior da escola. Se ambas as partes faltaram, a reposição autorizada vale 100%. |
| Há duas avaliações faltantes com pesos diferentes. | Uma reposição única pode gerar um resultado aplicado às duas, mantendo os pesos de cada avaliação. Se apenas uma for elegível, aplicar a prioridade definida no planejamento. |
| Recuperação da menor nota ou da média. | Comparar os resultados conforme a opção escolhida. Preservar o melhor. A avaliação qualitativa não entra na segunda chamada. |
| Duas médias concluídas, 6 e 9, com pesos 1 e 2. O terceiro período ainda está aberto. | A parcial é (6 × 1 + 9 × 2) ÷ 3 = 8. O período aberto não recebe zero. Uma pendência dentro de período encerrado continua identificada e requer tratamento próprio. |

Fontes de J04 — [ausência](../decisoes-pedagogicas.md#3-ausência-justificativa-e-segunda-chamada), [avaliação e recuperação](../decisoes-pedagogicas.md#4-composição-das-avaliações-médias-e-recuperação) e [média parcial](../decisoes-pedagogicas.md#média-parcial-e-pontos-para-alcançar-a-meta).

### 5. Fechar o período e emitir o boletim

A coordenação confere pendências com os responsáveis pelos registros. A equipe autorizada pode emitir um boletim parcial antes da conclusão, sem impedir a emissão dos demais alunos.

```mermaid
flowchart TD
  P[Período em acompanhamento] --> A[Coordenação revisa o período]
  A --> B{Falta chamada de aula ministrada?}
  B -->|Sim| C[Responsável regulariza a frequência]
  C --> A
  B -->|Não| D{Há outra pendência sem justificativa?}
  D -->|Sim| E[Professor ou coordenação resolve ou justifica]
  E --> A
  D -->|Não| F[Coordenação confirma e registra o fechamento]
  F --> S[Encerramento registrado com autoria e justificativas]
  P -->|Pedido de emissão individual| G{Resultado do aluno completo?}
  G -->|Sim| H[Equipe confere o boletim internamente]
  H --> T{Todas as notas foram publicadas?}
  T -->|Não| U[Aguardar publicação das notas antes de liberar à família]
  U --> T
  T -->|Sim| V[Boletim definitivo datado apto para liberação]
  G -->|Não| N{Emitir parcial agora?}
  N -->|Sim| I[Emitir parcial datado com notas publicadas e pendências]
  N -->|Não| O[Aguardar regularização]
  I --> J{Coordenação autorizou publicar o parcial?}
  J -->|Sim| K[Disponibilizar parcial identificado]
  J -->|Não| L[Manter sem publicação]
  V --> M[Aplicar regra de liberação da escola para entrega à família]
```

**Revisão documental J05.** Fechar o período e emitir um documento individual são ações distintas. O parcial pode ser emitido antes do fechamento. Sua inclusão em lote e sua publicação exigem autorização da coordenação. Uma nota salva que aguarda publicação não entra no parcial. Enquanto uma correção aguarda publicação, permanece a última nota publicada. Quando a correção é publicada, a nova versão datada preserva a anterior. A família vê a versão já liberada até a [republicação](../decisoes-pedagogicas.md#republicação-de-boletins-corrigidos). A equipe pode conferir as notas salvas internamente. A liberação do definitivo à família exige todas as notas publicadas e segue a autorização da escola, inclusive sem portal. Ver [fechamento](../decisoes-pedagogicas.md#fechamento-oficial-do-período) e [publicação dos boletins](../decisoes-pedagogicas.md#publicação-dos-boletins).

**Conferência J05.** Uma turma tem uma chamada pendente e um aluno com prova de reposição em aberto. O fechamento aguarda a chamada. A equipe pode emitir os boletins completos dos colegas e um parcial identificado para o aluno. Após a reposição, se a publicação é manual, a equipe confere o resultado salvo. A família só recebe o definitivo depois da publicação de todas as notas e da liberação do boletim pela escola. O primeiro ciclo pode terminar com a entrega impressa.

### 6. Consolidar o ano e registrar a progressão

**J06 · Esboço de 17/12/2026.** A coordenação acompanha os resultados dos períodos e a frequência acumulada. O professor confere os lançamentos da disciplina. A escola só registra a situação anual depois de resolver as pendências que afetam a decisão. A emissão de um boletim de período não encerra o ano.

#### Resultado por disciplina

```mermaid
flowchart TD
  A[Reunir resultados dos períodos e aproveitamentos] --> B{Há dados suficientes para a média anual?}
  B -->|Não| C[Manter pendência e verificar a regra do PPP]
  C -->|Após regularização ou decisão registrada| A
  B -->|Sim| D[Calcular média anual com os pesos da escola]
  D --> E{Atingiu a meta de aprovação direta?}
  E -->|Sim| F[Registrar resultado acadêmico da disciplina]
  E -->|Não| G{Tem direito à prova final?}
  G -->|Não| H[Aplicar a regra institucional para a disciplina]
  G -->|Sim| I{Há resultado da final?}
  I -->|Não| C
  I -->|Sim| J[Professor lança a nota e confere o cálculo após a final]
  J --> F
  H --> F
```

Por padrão, o estudante abaixo da meta tem direito à final. Quando houver um mínimo de acesso configurado, conferir a elegibilidade. A meta após a prova pode ser diferente da meta de aprovação direta. Exemplo ilustrativo do [cálculo da final](../decisoes-pedagogicas.md#prova-final-por-disciplina): média anual 6,30 com peso de 60% e prova 5,54 com peso de 40% resultam em 5,996. Com duas casas decimais e arredondamento de metade para cima, a média oficial é 6,00. A nota de prova 5,53 produz 5,99.

#### Frequência, conselho e passagem de ano

```mermaid
flowchart TD
  A[Reunir resultados por disciplina e frequência anual] --> B{Há indicação acadêmica de reprovação?}
  B -->|Sim| C[Encaminhar ao conselho e preservar o resultado original]
  C --> D[Registrar decisão por disciplina vinculada à ata]
  B -->|Não| E[Conferir a frequência aplicável]
  D --> E
  E --> F{Frequência abaixo do mínimo?}
  F -->|Sim| G[Coordenação confere dados e registra parecer]
  G --> H{Correção restabeleceu o mínimo?}
  H -->|Sim| I[Encerrar apenas a pendência de frequência]
  H -->|Não| J[Aguardar e registrar a decisão da instância competente]
  F -->|Não| K{Restam decisões ou resultados pendentes?}
  I --> K
  J --> K
  K -->|Sim| L[Manter caso aberto com o responsável]
  L -->|Após resolução| K
  K -->|Não| M[Registrar a situação final conforme o regimento]
  M -->|Progressão parcial autorizada| N[Identificar dependências para o ano seguinte]
  M -->|Demais resultados| O[Preservar a decisão no histórico escolar]
  N --> O
```

Os dois controles podem ser examinados em paralelo. A sequência do desenho serve à leitura. A ausência de deliberação mantém o caso aberto. O alerta de frequência insuficiente, por si só, não determina aprovação ou reprovação.

- **Conselho.** A coordenação registra por disciplina a aprovação pelo conselho ou a manutenção da reprovação. A escola pode atribuir o registro à secretaria responsável pela ata. Identificar a instância decisora e, se houver votação, unanimidade ou maioria. Atribuir o registro não transfere a competência de decidir.
- **Progressão parcial.** Conferir se a escola adota o regime, as séries e disciplinas elegíveis e o limite simultâneo. Registrar a série e o ano de origem. A dependência tem acompanhamento próprio ao lado da disciplina regular seguinte.
- **Continuidade.** Retomar J01 para nova anuência e J02 para rematrícula. A aprovação passada não renova a anuência institucional. Quando o aluno conclui a etapa ou sai da escola, preservar a situação final no histórico.

Fontes de J06 — [frequência](../decisoes-pedagogicas.md#frequência-e-resultado-final), [conselho](../decisoes-pedagogicas.md#conselho-de-classe-e-perfil-pedagógico-do-estudante) e [dependência](../decisoes-pedagogicas.md#disciplina-cursada-em-dependência).

## Pontos para validação com a escola

| Percurso | O que confirmar antes de considerar a jornada validada |
| --- | --- |
| J01 | Quem recebe a delegação na ausência da direção e quais atos entram nela? |
| J02 | Quais documentos impedem a efetivação e quem resolve divergências na vigência de uma transferência? |
| J03 | Quem faz a chamada por turno e quem regulariza o lançamento atrasado? |
| J04 | Que regra a escola adota para uma ausência sem segunda chamada e para uma média de período ainda incompleta? |
| J05 | Quem confere e entrega os boletins na primeira operação sem portal? Como tratar uma retificação depois da impressão? |
| J06 | Qual instância delibera sobre frequência insuficiente e quais regras de prova final, conselho e dependência constam no regimento? |

A revisão documental não substitui as respostas institucionais. Registrar diferenças entre os esboços e a rotina da escola antes da discussão de tecnologia.

## Referência histórica da aplicação anterior

As hipóteses abaixo pertencem ao levantamento anterior e servem como fonte de ideias. Referências históricas em [áreas e fluxos](../projeto/04-areas-fluxos-e-responsabilidades.md).

| Jornada | Entrada e sequência a conferir | Questões abertas |
| --- | --- | --- |
| Abertura e contexto | Escolher Coordenação ou Professor; selecionar ano, turma e disciplina conforme a tela. | O que permanece ao alternar área, módulo e tela? |
| Cadastro acadêmico | Acessar cadastros; consultar ou editar anos, turmas, disciplinas, ofertas, pessoas e vínculos. | Quais controles e pré-condições existem em cada formulário? |
| Diário | Abrir diário; selecionar contexto e registrar ou consultar aulas. | Quais ações e validações estão disponíveis no código atual? |
| Acompanhamento de notas | Selecionar contexto; consultar notas e pendências; abrir aluno e registrar acompanhamento. | Como preservar filtros, rascunhos e retorno? |
| Relatórios e dados | Selecionar relatório ou gestão; imprimir, exportar, importar ou restaurar. | Qual escopo cada formato leva e quais confirmações exige? |

Para cada jornada futura, documentar ator, objetivo, pré-condições, passos, telas, dados lidos e alterados, exceções, acessibilidade e critérios de aceitação. Não inferir autenticação ou permissões reais a partir da área selecionada.
