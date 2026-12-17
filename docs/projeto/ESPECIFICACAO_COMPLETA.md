# Castilho Gestão Escolar — Especificação do projeto

Versão documental 0.2 · Documento de planejamento.

Gerado a partir dos sete documentos fonte em `docs/projeto/`. Não editar este arquivo manualmente. As funcionalidades propostas não são declaradas como implementadas.

[Índice e manutenção](README.md) · [Especificação-base](../specs/gestao-academica.md)

Este pacote registra requisitos, dados, fluxos, arquitetura, etapas e aceitação. O proprietário continua como único usuário autorizado; acesso real por profissional é uma etapa futura.

---

## Visão do produto e limites de escopo

Versão documental 0.2. Base: especificação 0.1 e fonte do projeto 23b4e61a2949a20360f512b7edfbd48f9b6804b1. Esta documentação especifica evolução; não declara funcionalidades futuras como entregues.

### Objetivo

Castilho Gestão Escolar será um software de gestão acadêmica para cadastrar a estrutura escolar, registrar aulas e avaliações e acompanhar a evolução dos alunos. A coordenação administra a escola e acompanha todos os seus registros; professores trabalham nas ofertas de disciplina em que atuam. Daniel mantém acesso de proprietário.

O objetivo imediato é organizar as áreas e preparar cadastros e vínculos, preservando o acompanhamento acadêmico que já funciona. Evoluir o projeto existente; não descartar boletins, cálculos, pareceres ou relatórios.

### Como interpretar as decisões

| Marcador | Significado |
|---|---|
| C — Confirmado | Pedido explícito do proprietário ou regra acadêmica já confirmada no projeto |
| P — Proposto | Solução sugerida para cumprir o requisito; não é uma regra institucional aprovada |
| A — Aberto | Informação necessária antes da respectiva funcionalidade |
| V — Verificado | Comportamento ou estrutura identificado na base atual |

Solicitar documentação autoriza registrar propostas, mas não confirma fórmulas ou concessões de acesso que permanecem abertas. As entregas do plano devem manter essa distinção.

### Base atual

V: site estático HTML/CSS/JavaScript; manifesto aponta para `dist/`. Dados de origem incorporados e alterações locais ao navegador. Não há API, banco central nem identidade própria de professor/coordenador.

| Turma de 2026 | Alunos | Disciplinas |
|---|---:|---:|
| 9º ano do Ensino Fundamental | 26 | 19 |
| 1º ano do Ensino Médio | 45 | 23 |
| 2º ano do Ensino Médio | 51 | 23 |
| 3º ano do Ensino Médio | 38 | 22 |

Total verificado: 160 matrículas nas quatro listas. Isso não autoriza deduplicar pessoas entre listas por nome. A base inclui notas, registros SN/NC, justificativas, pareceres, intervenções, fechamentos, relatórios, importações e cópias portáteis. Cadastros completos e diário de aulas ainda serão acrescentados.

### Escopo e sequência

C: criar áreas Coordenação e Professor com navegação própria. Por enquanto, ambas são modos de trabalho do único proprietário; não são dois logins.

C: coordenação cadastra turmas, alunos, professores e disciplinas. O projeto prevê escola, ano letivo, responsáveis e matrículas para dar contexto e preservar histórico.

C: professor registra aulas e notas e consulta relatórios pertinentes. Coordenação acompanha esses registros na própria escola.

P: registrar necessidade/autorização de reposição, autoria e correções como processos rastreáveis. Reutilizar o motor de notas existente em ambas as áreas.

C: futuras escolas têm dados e configurações próprios; o Algoritmo permanece preservado. P: usar vínculos institucionais para acumular funções em escolas diferentes.

### Fora da entrega inicial

- Contas e permissões reais por profissional: fase posterior, antes de compartilhar dados por função.
- Portal de alunos/responsáveis, mensalidades, cobrança, folha, cursos pagos e venda de videoaulas.
- Aplicativo móvel nativo, notificações por WhatsApp/e-mail e geração automática de horários.
- Controle de presença individual: decisão A, independente do diário de conteúdo.
- Fórmula de aprovação após prova final: A; manter registros manuais.

Esses itens não se tornam requisitos por aparecerem como possibilidades. Pedidos novos devem ter especificação própria e impacto no plano.

### Resultados esperados

Um percurso completo para coordenação cadastrar turma, alunos, disciplinas e professores; outro para o professor lançar uma aula, notas e pareceres. Os relatórios leem a mesma base, com escopo contextual explícito. Um dado é registrado uma vez, e não copiado manualmente entre as duas áreas.

### Invariantes de preservação

1. Alternar área não altera nenhum dado acadêmico.
2. Regra nova não recalcula anos encerrados sem operação explícita e revisável.
3. Ausência de dado não é zero nem prova de ausência.
4. Inativar aluno/professor não apaga os seus registros anteriores.
5. Importação mantém origem e permite revisar correspondências e conflitos.
6. Seleção de área e filtros no navegador não são mecanismos de segurança.


---

## Requisitos funcionais e regras acadêmicas

Os IDs originais CAD, DIA, NOT e FEC remetem à [especificação-base](../specs/gestao-academica.md). Aqui são detalhados campos, validações e comportamentos para implementação. Requisitos novos têm IDs próprios. Estado: especificados, não implementados por este pacote documental.

### Áreas e seleção de contexto

| ID | Requisito | Critério observável |
|---|---|---|
| AREA-01 | Entrada com Coordenação e Professor | Ambas acessíveis ao proprietário; a área selecionada é identificada no cabeçalho |
| AREA-02 | Alternar área mantendo dados | Notas, políticas, pareceres e fechamentos coincidem antes/depois |
| AREA-03 | Contexto único | Escola, ano, turma, disciplina e período aparecem somente quando pertinentes à tela |
| AREA-04 | Professor sem vínculos | Mostrar estado vazio e caminho para cadastrar/atribuir docente; não inferir turmas pelo nome |
| AREA-05 | Seleção docente no modo proprietário | Identificar o professor cujo trabalho está sendo consultado, sem simular login ou atribuir-lhe autoria autenticada |

### Cadastros

| Requisito | Campos para novos registros | Validações e limites |
|---|---|---|
| CAD-01 — Escola, ano e turma | Escola: nome e situação; ano: identificação/datas; turma: ano, nome, série/etapa, turno e situação | Escola existente preservada; turma sempre pertence a um ano de uma escola; nome não é ID |
| CAD-02 — Disciplina e oferta | Disciplina: código/nome/situação; oferta: turma, disciplina, carga em aulas e duração de referência | Impedir oferta equivalente duplicada; admitir várias ofertas da mesma disciplina em turmas diferentes |
| CAD-03 — Professor e vínculo | Professor: nome/situação, contato profissional opcional; vínculo: professor, oferta e vigência | Sem exigir conta; substituição mantém vínculo anterior encerrado e autoria antiga |
| CAD-04 — Aluno, responsáveis e matrícula | Aluno: nome, nascimento quando informado; responsável: nome, relação, contatos necessários; matrícula: aluno, turma, situação e datas conhecidas | Permitir homônimos; não inventar responsáveis ou nascimento do legado; dados incompletos devem ser indicados |
| CAD-05 — Vigência e inativação | Datas conhecidas e motivo da alteração | Histórico permanece consultável; aplicabilidade das avaliações respeita matrícula e regra aprovada |
| CAD-06 — Integridade | Identificadores e referências válidas | Sem exclusão silenciosa em cascata; detectar duplicidades antes de salvar |
| CAD-07 — Legados | Origem e estado de conferência | Campos novos ausentes não impedem consultar as notas existentes |

P: datas exatas exigidas em novos vínculos/matrículas terão validação de início ≤ fim. Para o legado sem data, armazenar desconhecido e exigir conferência quando uma operação depender dessa data. Nunca substituir desconhecido pelo início do ano sem revisão.

Cadastro de aluno ativo e matrícula ativa são conceitos distintos. Transferência encerra a matrícula pertinente; não torna necessariamente a pessoa inativa no cadastro global da escola.

### Diário de aulas

DIA-01 a DIA-10 preservam a especificação-base. P: cada encontro recebe ID, oferta, docente responsável, data local, identificação de horário/sequência, situação, conteúdo e unidades de aula/duração. Observações são opcionais.

Proposta de estados:

| Estado | Conteúdo exigido | Entra na carga ministrada? |
|---|---|---|
| Rascunho | Contexto mínimo para retomar edição | Não |
| Prevista | Data/contexto e quantidade planejada | Não |
| Ministrada | Conteúdo, quantidade, duração e responsável | Sim |
| Cancelada | Motivo; mantém o registro anterior | Não |

P: o encontro pode agrupar unidades com a mesma duração. Se duas aulas tiverem durações diferentes, registrar unidades separadas e somar seus minutos, sem multiplicar por uma duração arbitrária.

- Confirmar como ministrada é uma ação explícita. Calendário ou horário não comprovam realização.
- Evitar duplicidade por oferta, data e intervalo/identificador de encontro. Duas aulas no mesmo dia são válidas quando representam unidades distintas.
- Correção de ministrada ou cancelamento registra antes/depois e motivo; não apaga o lançamento.
- Aula fora do calendário, período ou vigência exige conferência. O vínculo substituto precisa ser registrado quando aplicável.
- Saldo em aulas = previstas − ministradas quando as unidades forem comparáveis; minutos previstos/ministrados devem aparecer separadamente. Valores acima da previsão ficam visíveis, sem truncar para zero.
- Dias com aula são datas distintas no escopo; não somar dias por professor/disciplina para obter dias letivos da escola.
- Diário registra conteúdo e realização. Presença/faltas de cada aluno permanece decisão A.

Exemplo obrigatório: duas aulas de 50 minutos na sexta-feira = 2 aulas, 100 minutos e 1 dia com aula; não 2 dias.

### Avaliações, notas e reposições

NOT-01 a NOT-10 são preservados. Regra confirmada do Algoritmo de 2026:

| Item | Comportamento |
|---|---|
| Referência | 7,0 trimestral e anual |
| MP | Média de V1, V2 e V3, conforme arredondamento/truncamento configurado |
| REC | Substitui uma única menor AV se for maior; empate na menor AV substitui apenas uma |
| MF | Média das três AV depois da substituição aplicável |
| Pontos anuais | MF1 + MF2 + MF3; meta 21 |
| MFP | Média das três MF completas; não substituir por parcial sem identificação |
| PF, MFG e SF | Manuais; não inferir aprovação ou fórmula da final |

O modo manual conserva médias do boletim ou digitadas; o automático recalcula conforme a configuração da disciplina. Mostrar a procedência evita apresentar média manual como necessariamente derivada das AV atuais.

Pontos trimestrais somam três AV após a REC aplicável; REC não é quarta parcela. Somas incompletas precisam identificar quantidade e períodos/avaliações faltantes. “MF indisponível” é informativo, não mais uma pendência a lançar.

| Registro do resultado | Valor de cálculo | Pendência |
|---|---|---|
| Sem registro | Ausente | Avaliação aplicável precisa ser regularizada |
| Nota 0 a 10 | Valor numérico, inclusive zero | Sem pendência de nota; podem existir outras obrigações |
| NC | Zero e não comparecimento confirmado | Exige motivo/responsável; justificativa ausente é ocorrência própria |
| SN | Sem nota; não é zero | Registro explícito com motivo/responsável; média pode ficar indisponível |

Validação: NC exige nota 0; SN exige valor numérico ausente. Não admitir pares contraditórios num backup ou importação. Avaliação não aplicável por matrícula/dispensa é uma decisão de aplicabilidade separada, com motivo; não transformar automaticamente em SN ou zero. Sua regra institucional permanece A quando não definida.

Uma AV abaixo de 7 pode exigir REC segundo a política do trimestre. Preservar a opção já existente de dispensar pendência quando MF ≥ 7 nos períodos configurados. Desligar a conferência não altera o cálculo da REC que foi lançada.

Reposição de avaliação ≠ recuperação de desempenho. P: necessidade pode estar pendente, concluída ou dispensada. A coordenação autoriza/dispensa; professor informa fatos e registra o resultado autorizado. Conclusão exige nota na avaliação de origem. Guardar a avaliação original, motivo e resultado aplicado sem contar duas notas na média. Nota independente de reposição e sua regra de prevalência precisam de especificação anterior à implantação.

### Conferência e fechamento

FEC-01 a FEC-06: conservar fechamento de notas por turma/período, prévia de totais, responsável, justificativa, ciência, regularização explícita, ata e reabertura justificada.

P: enviar para conferência é uma indicação do professor, não fechamento nem aprovação automática. Não bloquear lançamentos só porque o professor sinalizou conferência sem definir esse comportamento.

No fechamento, aplicar a regra existente de SN/NC confirmada pelo operador; registros complementares derivados de recálculo precisam constar na ata. Período fechado não aceita edição nem importação sobre as notas até reabertura. O histórico não some quando as pendências operacionais deixam de aparecer.

Fechamento de notas não certifica nem bloqueia automaticamente o novo diário. A regra de encerramento do diário está aberta.

### Relatórios e intercâmbio

REL-01 — Mesma regra e mesma base produzem os mesmos valores nas duas áreas; o escopo define quais registros são acessíveis.
REL-02 — Mostrar escola, ano, turma/disciplinas, período, filtros, data e quantidade de registros usados; ausentes não entram como zero estatístico.
REL-03 — Relatório impresso inclui todos os resultados do filtro, sem limite da página da tabela.
REL-04 — Preservar JSON/CSV/Excel/PDF/HTML conforme capacidades atuais. Distinguir backup completo, exportação de notas, relatório e fotografia para consulta.
REL-05 — Nova versão de backup incorpora cadastros/vínculos/diário sem perder legado; exportação de notas não promete transportar todo o cadastro.
REL-06 — No modo multiusuário, aplicar o escopo também aos arquivos exportados; não apenas às linhas visíveis.
REL-07 — Resumo geral de pendências por turma e trimestre aparece na visão anual conforme decisão existente. Média indisponível continua informativa.

### Requisitos de qualidade

NFR-01 — Operar por teclado com foco visível; rótulos textuais e mensagens de validação junto ao campo; cor não é o único indicador.
NFR-02 — Adaptar menu/filtros a telas pequenas; tabelas podem rolar internamente sem alargar toda a página.
NFR-03 — Preservar busca, ordenação, página e contexto ao abrir/fechar detalhes. Uma busca só da tabela deve ser diferenciada do filtro que alimenta os indicadores.
NFR-04 — Aplicar importação/restauração de modo atômico após prévia; erro não deixa a coleção parcialmente substituída.
NFR-05 — Futuro servidor deve detectar concorrência, garantir integridade e auditar a mesma transação que altera o dado.
NFR-06 — Medir desempenho usando base sintética comparável às quatro turmas e testar volumes maiores antes de definir limites de produto. Não prometer escala com base apenas no protótipo local.
NFR-07 — Dados de demonstração e cenários de teste são fictícios; não colocar dados pessoais reais em exemplos, logs ou capturas públicas.


---

## Modelo de dados e ciclo de vida

Modelo lógico proposto, independente do banco/linguagem. Não é um esquema SQL instalado. Escolher representação física e migrações na etapa arquitetural correspondente.

### Identidade e escopo

**Nota de conciliação de 17/12/2026.** Neste modelo histórico, Matricula reúne aluno, turma e vigência. Corresponde à enturmação no [glossário do produto](../constitution.md#2-glossário). Na [regra de numeração vigente](../decisoes-pedagogicas.md#número-de-matrícula-do-aluno), a troca de turma preserva o número institucional. Esta distinção de vocabulário não altera dados ou formatos.

DAT-01 — Usar ID estável opaco para cada entidade. Nome, número da chamada e posição na lista são atributos, nunca chaves globais.
DAT-02 — Todos os registros institucionais pertencem a uma escola. Referências entre turma, oferta, aluno/matrícula e docente precisam respeitar essa escola.
DAT-03 — Datas acadêmicas são datas locais; instantes de auditoria são timestamps com fuso/UTC na persistência e exibição local. Não deslocar a data da aula por conversão de timestamp.
DAT-04 — Quantidades são inteiras positivas; duração em minutos é positiva quando informada. Nota usa representação decimal e política explícita; evitar mudança de resultado por ponto flutuante na migração.
DAT-05 — Campos desconhecidos do legado ficam nulos com estado de conferência; não gerar informação biográfica, contatos, vigência ou autoria fictícia.

### Dicionário principal

| Entidade | Campos principais propostos | Integridade |
|---|---|---|
| Escola | id, nome, logo, situação | ID não muda ao renomear |
| AnoLetivo | id, escolaId, identificação, início, fim, tipo de períodos, situação | Pertence à escola; datas válidas; configuração versionada |
| PeriodoLetivo | id, anoId, ordem, nome, início, fim | Ordem única no ano; datas dentro do ano; sobreposição exige regra explícita |
| Turma | id, anoId, identificação, etapa/série, turno, situação | Não reutilizar ID de turma de outro ano |
| Disciplina | id, escolaId, código, nome, situação | Nome igual em escolas diferentes não cria compartilhamento |
| OfertaDisciplina | id, turmaId, disciplinaId, carga prevista, duração de referência, políticaId | Uma disciplina pode ter várias ofertas; turma/ano e política compatíveis |
| Professor | id, escolaId, nome, contato profissional, situação | Pessoa profissional distinta da conta de acesso |
| VinculoDocente | id, professorId, ofertaId, início, fim, papel | Vigência válida; trocas não apagam vínculo anterior |
| Aluno | id, escolaId, nome, nascimento opcional, situação | Permitir homônimos; número de chamada pertence à matrícula |
| Responsavel | id, escolaId, nome, contatos necessários | Sem login obrigatório; minimizar dados coletados |
| VinculoResponsavel | id, alunoId, responsavelId, relação, vigência, indicação de responsabilidade | Vínculo específico; não inferir responsabilidade pela igualdade de sobrenome |
| Matricula | id, alunoId, turmaId, número de chamada, início, fim, situação | Sem duplicidade ativa equivalente; transferência encerra a matrícula pertinente |
| EncontroAula | id, ofertaId, vinculoDocenteId, data, intervalo/sequência, situação, conteúdo, observações | Contexto consistente; mesmo dia pode ter mais de um encontro |
| UnidadeAula | id, encontroId, duraçãoMinutos | Uma unidade letiva; soma fornece aulas e minutos sem confundir dias |
| Avaliacao | id, ofertaId, periodoId, tipo/código, data, situação de aplicação | Tipo definido na política; não presumir exatamente V1/V2/V3 em todas as escolas |
| ResultadoAvaliacao | id, matriculaId, avaliacaoId, nota, situaçãoRegistro, motivo, autoria, revisão | Um resultado atual por matrícula/avaliação; histórico separado |
| ReposicaoAvaliacao | id, resultadoOrigemId, necessidade, decisão, motivo, responsável, data, resultado aplicado | Rastrear origem e não duplicar peso na média |
| PoliticaAcademicaVersao | id, escolaId, vigência/ano, regras, arredondamento, versão | Instância histórica imutável depois de usada em fechamento |
| Parecer | id, matriculaId, ofertaId/escopo, periodoId opcional, texto, autoria | Não anexar por nome do aluno |
| Intervencao | id, matrícula/escopo, descrição, acompanhamento, conclusão, autoria | Preservar histórico e regras de visibilidade próprias |
| Fechamento | id, turmaId, periodoId, escopo, responsável, motivo, instante, prévia, decisões | Ata não é apagada por reabertura |
| LoteImportacao | id, escolaId, origem, data, estado, correspondências, conflitos | Um lote revisado/aplicado tem rastreabilidade |
| ValorOriginal | id, loteId, localização, campo, valor bruto | Separado do resultado de trabalho |
| EventoAuditoria | id, entidade, entidadeId, autor/contexto, instante, antes, depois, motivo | Não afirmar identidade autenticada no modo local |

### Relações essenciais

Uma escola tem anos letivos; um ano tem turmas e períodos. A disciplina é oferecida à turma através de OfertaDisciplina. O vínculo liga um professor a uma oferta, e não ao nome textual da turma.

Um aluno tem matrículas ao longo dos anos. O resultado de avaliação pertence à matrícula. Transferir para outra turma cria/ativa uma nova matrícula com histórico de origem; a regra de aproveitamento de notas é decisão institucional, não cópia automática.

```mermaid
erDiagram
    ALUNO ||--o{ MATRICULA : possui
    TURMA ||--o{ MATRICULA : recebe
    MATRICULA ||--o{ RESULTADO : possui
    AVALIACAO ||--o{ RESULTADO : origina
```

Uma oferta tem avaliações e encontros de aula. Conteúdo é registrado uma vez no encontro da oferta, não repetido em um registro para cada aluno.

```mermaid
erDiagram
    PROFESSOR ||--o{ VINCULO_DOCENTE : exerce
    OFERTA ||--o{ VINCULO_DOCENTE : recebe
    VINCULO_DOCENTE ||--o{ ENCONTRO : responsabiliza
    ENCONTRO ||--|{ UNIDADE_AULA : agrupa
```

O cadastro de professor e a identidade da conta poderão estar relacionados futuramente; não são a mesma entidade. Na fase local, o proprietário seleciona o contexto do profissional e o histórico registra que se trata de operação local.

### Pessoas em mais de uma escola

P: manter escopo institucional explícito em alunos/professores na primeira modelagem. Não juntar cadastros entre escolas por nome ou contato. Cada profissional tem uma conta e um login distintos por instituição. A conta reúne somente as funções exercidas naquela instituição. A autenticação, a administração dos vínculos e permissões e a revogação de acesso são independentes entre instituições. Ver [conta por instituição e múltiplas funções](../decisoes-pedagogicas.md#conta-por-instituição-e-múltiplas-funções).

### Resultados e médias

O resultado atual terá situação sem registro, nota, NC ou SN. NC requer zero; SN requer nota nula e justificativa/responsável. Para matrícula sem obrigação de realizar a avaliação, guardar aplicabilidade com motivo/decisão, sem criar resultado zero. Essa aplicabilidade não muda retroativamente a política do legado sem revisão.

MP, MF, pontos e MFP calculados devem registrar a versão da política usada. Na migração, preservar separadamente média informada pelo boletim ou pelo operador e valor derivado. Diferenças são itens de revisão, não autorização para substituir o boletim.

Não impor fórmula geral de MFP/REC/final a todos os anos e escolas. O Algoritmo de 2026 mantém três trimestres, referência 7 e meta 21. Bimestres e semestres são suportes futuros, com política a definir antes de calcular.

### Ciclo de vida e exclusão

- Escola, disciplina, pessoa e turma: inativação preserva histórico; exclusão de registro já referenciado não é fluxo comum.
- Vínculo docente: encerramento com vigência; notas antigas mantêm autor/vínculo original.
- Matrícula: ativa, transferida, cancelada ou concluída. Situação cadastral da pessoa é independente.
- Aula: rascunho/prevista/ministrada/cancelada propostos; edição não apaga a versão anterior de um lançamento efetivo.
- Fechamento: sucessão de eventos fechar/reabrir; o estado atual deriva da sequência válida.
- Importação: preparada, em revisão, aplicada ou rejeitada; repetir o mesmo lote não pode duplicar cadastros/resultados.

### Restrições futuras de banco

P: índices de listagem por escola/ano/turma/oferta/período; chaves estrangeiras consistentes; unicidade da matrícula equivalente, oferta equivalente e resultado atual por avaliação. Co-docência, períodos especiais e múltiplas matrículas exigem regra explícita antes de impor proibições globais de sobreposição.

No servidor, resultados/auditoria e fechamento/decisões devem gravar atomicamente. Versão de registro/revisão detecta conflito entre duas edições. O banco central será fonte oficial de trabalho; snapshots e cache local indicam a sua data e não a substituem silenciosamente.


---

## Áreas, fluxos de uso e responsabilidades

O percurso e a matriz de três perfis retratam o planejamento anterior. Para o novo produto, consultar as [responsabilidades por função](../decisoes-pedagogicas.md#funções-institucionais), os trechos datados e a seção Demandas por perfil. Selecionar uma área na cópia local não autentica profissionais.

### Entrada e navegação

P: tela inicial com marca, escola atual e duas escolhas: Coordenação e Professor. Texto curto informa que o proprietário está usando áreas de trabalho. Permitir alternância no cabeçalho, sem duplicar ou limpar dados. Na consulta portátil, manter a indicação de somente consulta e impedir ações de lançamento.

| Área | Menu proposto | Início |
|---|---|---|
| Coordenação | Início, Turmas, Cadastros, Diários, Notas, Pendências, Relatórios, Gestão, Regras | Turmas, pendências prioritárias e situação dos períodos |
| Professor | Início, Minhas turmas, Diário, Notas, Acompanhamento, Relatórios | Ofertas atribuídas, próximo lançamento e registros por conferir |

Não mostrar todos os formulários no início. Cadastros se divide em Escola/ano, Turmas, Disciplinas/ofertas, Professores/vínculos e Alunos/matrículas/responsáveis. Cada listagem oferece busca, situação e ações de criar/editar/inativar pertinentes.

Na fase de proprietário, o professor selecionado é contexto de visualização. Se nenhum vínculo existir, apresentar “Nenhuma turma atribuída” e acesso à coordenação para cadastro. Não atribuir todas as disciplinas a Daniel por suposição.

### Estrutura visual por tela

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

### Percurso de cadastro da coordenação

1. Selecionar escola e ano; consultar se a turma já existe.
2. Cadastrar turma e seu turno/série, sem renomear a turma antiga para o novo ano.
3. Oferecer disciplinas à turma e informar carga prevista e política acadêmica aplicável.
4. Cadastrar ou selecionar professores e atribuir vínculos com vigência.
5. Cadastrar ou localizar aluno por identificador, conferir homônimos e criar matrícula.
6. Associar responsáveis e indicar informações ausentes sem fabricá-las.
7. Abrir o resumo da turma e conferir alunos, disciplinas, professores e configuração.

Dados mínimos devem ser suficientes para criar uma turma de teste por formulários, sem editar JSON. Valores ausentes dos boletins legados ficam indicados para complementação posterior.

### Percurso do professor — aulas

1. Escolher a oferta de sua turma e disciplina.
2. Conferir data, professor/vínculo e encontro/horário.
3. Informar conteúdo e quantidade/duração das unidades de aula.
4. Salvar rascunho ou confirmar ministrada. Avisos de calendário/vigência pedem conferência.
5. Conferir resumo de aulas e minutos realizados, com saldo previsto.
6. Corrigir/cancelar com motivo quando necessário, mantendo histórico.

Exceções: sem vínculo válido, não atribuir aula a outro docente silenciosamente; data fora do calendário não é ausência automática; duas aulas no mesmo dia não são duplicidade por si só.

### Percurso do professor — notas

1. Escolher turma/disciplina/período e avaliação.
2. Lançar nota ou situação explícita; validar 0–10 e diferença entre vazio, zero, NC e SN.
3. Abrir pendências e regularizar avaliações/REC pertinentes.
4. Registrar fatos de ausência/reposição; autorização e dispensa institucional seguem a decisão da coordenação.
5. Conferir médias e sua procedência, registrar pareceres/intervenções e emitir relatório da seleção.
6. Sinalizar pronto para conferência, quando esse fluxo for implantado. Isso não fecha o período automaticamente.

### Percurso da coordenação — acompanhamento e fechamento

1. Escolher escola/turma/período e abrir pendências agrupadas.
2. Distinguir registro ausente de média indisponível e de obrigação não aplicável.
3. Consultar professor, aluno e origem antes de decidir exceções.
4. Abrir prévia de fechamento; revisar totais por avaliação e justificativas.
5. Regularizar individualmente ou confirmar lote permitido; registrar responsável, motivo e ciência.
6. Guardar ata; período fechado torna-se consulta até reabertura justificada.

O fechamento atual de notas não é fechamento do diário. A carga de aulas continuará sendo conferida separadamente até definir o encerramento do diário.

### Matriz funcional para a fase de usuários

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

#### Demandas por perfil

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

### Comportamentos em erro e estados vazios

Formulário inválido mantém dados digitados e identifica o campo. Falha ao salvar informa que o registro não foi confirmado. Importação rejeitada preserva a base anterior. Filtro sem resultados mostra o contexto e opção de limpar. Edição concorrente futura oferece comparação e nova confirmação, sem sobrescrever o outro operador silenciosamente. Período fechado indica consulta e caminho de reabertura para a função autorizada.


---

## Arquitetura, migração e operação

Proposta técnica para orientar decisões; nenhum backend é instalado por esta documentação.

### Direção arquitetural

ARQ-01 — Um sistema modular e uma fonte de dados de trabalho. Coordenação e Professor reutilizam os mesmos casos de uso, motor de notas e relatórios; diferenças de navegação e escopo não criam dois produtos independentes.
ARQ-02 — Separar apresentação, casos de uso, regras acadêmicas e persistência. Encapsular o acesso atual ao navegador em um repositório/adaptador para não espalhar a dependência de localStorage nos novos módulos.
ARQ-03 — Organizar módulos de instituição/calendário, cadastros/matrículas, vínculos docentes, diário, avaliações/resultados, acompanhamento, relatórios/importação e auditoria. Contratos explícitos entre módulos; não usar a página/tabela como banco de dados.
ARQ-04 — Não extrair toda a aplicação para outro framework antes de entregar o primeiro percurso. Refatorar o necessário com testes de preservação e uma mudança de cada vez.

### Contratos de operações, sem fixar API HTTP

| Operação | Entrada essencial | Efeito e garantia |
|---|---|---|
| CriarMatricula | Escola, aluno, turma, vigência/situação | Matrícula consistente, sem duplicidade equivalente |
| AtribuirDocente | Professor, oferta, vigência | Vínculo explícito; não muda autoria anterior |
| RegistrarAula | Oferta, vínculo, data, unidades, conteúdo, situação | Atualiza diário e carga conforme situação, com histórico |
| RegistrarResultado | Matrícula, avaliação, valor/situação, revisão conhecida | Valida nota/situação e aplica política pertinente |
| DecidirReposicao | Origem, decisão, motivo, responsável | Mantém decisão e resultado aplicado rastreáveis |
| ConferirFechamento | Turma, período, versão dos dados | Prévia reprodutível dos registros a regularizar |
| FecharNotas | Prévia, decisões, ciência, motivo | Operação atômica e ata; recusar prévia desatualizada |
| ReabrirNotas | Fechamento, motivo, responsável | Novo evento; mantém ata anterior |
| ImportarLote | Origem e correspondências revisadas | Tudo aplicado ou nada; conflitos não são silenciosos |
| EmitirRelatorio | Escopo, período, filtros, formato | Mesmos números e regra das telas; sem corte da paginação |

Futuro servidor valida identidade, capacidade, escopo e estado antes de executar cada comando. O cliente não envia um papel que o servidor aceite como prova de autorização.

### Evolução do armazenamento local

MIG-01 — Preservar leitura de backups antigos e do seed incorporado. Versionar novos dados de cadastros e diário; não reutilizar um campo antigo para outro significado.
MIG-02 — Criar IDs e mapa de correspondência de legado, incluindo turma/dataset e número antigo, preservando originais. IDs 01 de turmas diferentes não são iguais; nomes iguais exigem revisão.
MIG-03 — Novos cadastros compartilham a origem de contexto das telas antigas por adaptador. Não manter duas listas independentes de alunos/turmas para edição simultânea.
MIG-04 — Campos biográficos/docentes ausentes continuam desconhecidos. Não fazer migração que atribui professores ou responsáveis por palpite.
MIG-05 — Fazer prévia por entidades: novos, reconhecidos, alterados, conflitantes e ignorados por período fechado. Verificar totais antes de aplicar.
MIG-06 — Guardar backup restaurável e validar resultado de migração com notas, políticas, SN/NC, justificativas, pareceres, intervenções, logos e histórico.
MIG-07 — Comparar a base de origem com a migrada sem recalcular automaticamente médias manuais. Possuir caminho documentado de retorno à base anterior.

### Entrada futura do banco central

P: migrar primeiro uma cópia de teste; validar integralmente os vínculos e amostras independentes dos resultados. Só trocar a fonte de escrita depois de comprovar o percurso cadastro → diário/notas → relatório → backup/restauração.

Depois da troca, servidor é a fonte de trabalho. A cópia local é cache/rascunho/fotografia identificada. Não mesclar silenciosamente três versões concorrentes de uma turma (seed, navegador e servidor). Sincronização offline com conflitos é expansão própria, não efeito automático da migração.

Banco deverá oferecer transações, chaves/referências consistentes e controle de revisão. Comparar versão conhecida do registro antes de salvar para evitar última edição vencer silenciosamente. Datas e autor autenticado são registrados pelo servidor; a alteração do dado e seu evento de auditoria pertencem à mesma transação.

### Alternativas de backend e hospedagem

Decisão A em ADR-04. Não haverá dois backends construídos em paralelo.

- Continuidade integral em Sites: o contrato de hospedagem inspecionado permite servidor Worker ES module e armazenamento compatível; o projeto atual ainda é estático. Verificar suporte, autenticação e persistência antes de implantar o servidor.
- Rota Python/VS Code: Django com banco relacional é uma alternativa coerente com a experiência do proprietário, mas requer hospedagem compatível com Python e conexão planejada com o front. Não presumir execução de Django no Worker/HTML atual.

Os grupos/permissões de Django não produzem automaticamente filtragem por escola, turma ou vínculo docente; autorização de objetos e consultas exige desenho explícito. Referências técnicas oficiais estão na especificação-base; não há versão de dependência escolhida neste pacote.

### Acesso e escopo na fase multiusuário

ARQ-05 — Autorizar listagem, detalhe, criação/edição, pesquisa, relatório, importação e exportação no servidor. Não bastam menus ocultos nem checagem só no carregamento inicial.
ARQ-06 — Separar cadastro profissional de conta autenticada. Vínculo institucional define escola e capacidades; vínculo docente define ofertas e vigência. Uma pessoa pode acumular funções.
ARQ-07 — Professor A não acessa oferta de B só por conhecer o ID. Coordenação da escola A não acessa dados de B. Conta inativada/permissão removida deve perder operações futuras.
ARQ-08 — Não enviar o dataset completo de todas as escolas ao navegador de um usuário com escopo limitado. A fonte incorporada e a exportação integral atuais só são adequadas ao modo proprietário autorizado.
ARQ-09 — Exportações de consulta futuras contêm apenas o escopo autorizado e sua data; o arquivo gerado pode ser copiado, portanto não é um mecanismo de revogação posterior.

### Backup, recuperação e observabilidade

Preservar mecanismos atuais até haver substituto validado. Para o banco central, especificar rotina de backup, retenção e responsável antes da produção multiusuário; simular restauração e documentar o resultado. Metas de disponibilidade e perda de dados ainda são decisões A, não promessas deste documento.

Logs operacionais identificam falha e contexto por IDs, sem despejar boletins, pareceres ou credenciais. Auditoria acadêmica é separada de log de erro. Exportações e importações devem registrar o que foi gerado/aplicado e seu escopo sem afirmar que gerar um arquivo comprova que foi salvo pelo usuário.

### Entrega incremental

Uma entrega reúne especificação, implementação limitada, verificação e registro de resultado. Documentação de recursos futuros não altera as políticas em uso. Não trocar o manifesto de hospedagem nem remover o HTML portátil na etapa de áreas/cadastros.


---

## Plano de execução, backlog e critérios de aceitação

Estado deste documento: planejamento. Nenhuma tarefa abaixo deve ser marcada como implementada só porque foi especificada.

### Sequência e dependências

| Etapa | Entrega revisável | Dependência | Saída obrigatória |
|---|---|---|---|
| E0 | Pacote de especificação | Base atual | Acordos/propostas/abertos identificados e rastreáveis |
| E1 | Áreas e estrutura visual | E0 | Alternar sem alterar dados; todas as funções antigas continuam acessíveis |
| E2 | Cadastros e vínculos | E1 + mapa de identidade | Cadastrar turma/aluno/docente e vínculos pelos formulários; legado preservado |
| E3 | Diário de aulas | Ofertas e vínculos de E2 | Registrar/corrigir aula, conferir carga e imprimir diário |
| E4 | Integração acadêmica | Matrículas/ofertas de E2; diário E3 para relatório integrado | Notas/pareceres/pendências usam contexto consistente e mesmas regras |
| E5 | Calendário e novos formatos | Política aprovada para cada novo formato | Configurar período sem alterar 2026; cálculos/importação/relatórios coerentes |
| E6 | Banco e autenticação | ADR de backend; base migrável e testes de escopo | Operação central, restauração comprovada e isolamento de usuários/escolas |

Preparação arquitetural de E6 acontece desde E2, mas não exige introduzir contas na experiência inicial. Antes de uso por outros profissionais, E6 precisa estar pronta. Não inventar prazos sem estimar as tarefas sobre a base real.

### Backlog de entregas completas

| Tarefa | História de uso | Dependências | Verificação principal |
|---|---|---|---|
| B01 | Como proprietário, escolho Coordenação ou Professor e alterno | E0 | ACE-01, T01 |
| B02 | Como operador, navego com menu recolhível, contexto único e rodapé curto | B01 | UI-01 a UI-10, T02 |
| B03 | Como coordenador, cadastro ano e turma preservando os anteriores | B01 | CAD-01, T03 |
| B04 | Como coordenador, cadastro disciplina e sua oferta na turma | B03 | CAD-02, T04 |
| B05 | Como coordenador, cadastro professor e atribuo oferta com vigência | B04 | CAD-03, ACE-04, T05 |
| B06 | Como coordenador, cadastro aluno/responsáveis e sua matrícula | B03 | CAD-04/07, ACE-02/03, T06 |
| B07 | Como coordenador, transfiro/inativo sem perder histórico | B05/B06 | CAD-05/06, ACE-05, T07 |
| B08 | Como professor, registro encontro e unidades ministradas | B05 | DIA-01 a DIA-05, ACE-06, T08 |
| B09 | Como professor, corrijo/cancelo aula com rastreabilidade | B08 | DIA-06/08, T09 |
| B10 | Como coordenador, comparo carga prevista e ministrada | B08/B09 | DIA-07, REL-01/02, T10 |
| B11 | Como professor, lanço resultado/parecer na matrícula correta | B04/B06; compatibilidade com legado | NOT-01 a NOT-10, ACE-07/08, T11 |
| B12 | Como coordenador, confiro e fecho notas com ata | B11 | FEC-01 a FEC-06, ACE-09, T12 |
| B13 | Como operador, imprimo/exporto o escopo completo filtrado | B10/B11 | REL-01 a REL-07, ACE-10, T13 |
| B14 | Como coordenador, configuro calendário e novo formato de período | Política e decisões pertinentes | E5, T14 |
| B15 | Como proprietário, migro uma cópia e valido restauração | B03–B13 + ADR-04 | MIG-01 a MIG-07, ACE-12, T15 |
| B16 | Como usuário autenticado, acesso somente escopo autorizado | B15 + decisões de papéis | ARQ-05 a ARQ-09, ACE-11, T16 |

Dependências permitem trabalho técnico independente, mas cada entrega deve ser revisável por percurso completo. Não criar todos os menus com páginas vazias e anunciar os módulos como prontos.

### Cenários de aceitação detalhados

| Teste | Dado / Quando | Resultado esperado |
|---|---|---|
| T01 | Base do Algoritmo com notas/pareceres/fechamentos; alternar áreas | Dados acadêmicos e regras idênticos; navegação muda e o proprietário mantém acesso |
| T02 | Navegar por teclado e abrir detalhe no computador/tela pequena | Foco visível, menus acessíveis e retorno ao mesmo filtro/página; sem alargamento global da página |
| T03 | Turma de 2026 existente; criar turma de 2027 | Novo ID/contexto; nenhum dado de 2026 é renomeado ou transferido automaticamente |
| T04 | Física I cadastrada; oferecer em duas turmas | Ofertas independentes com cargas e resultados separados; impedir duplicação equivalente na mesma turma |
| T05 | Professor com dois vínculos; substituir em um | Apenas a oferta escolhida recebe novo vínculo; autoria anterior permanece |
| T06 | Dois alunos de mesmo nome; matricular e lançar resultado para um | Identificadores distinguem pessoas; nascimento/contato ausente não é inventado |
| T07 | Aluno transferido com notas antigas | Matrícula anterior e notas permanecem; futuras obrigações respeitam vigência/regra definida; sem copiar notas por suposição |
| T08 | Dois encontros/unidades de 50 minutos na mesma data | 2 aulas, 100 minutos e 1 dia no escopo; aula só prevista não entra na carga ministrada |
| T09 | Aula ministrada corrigida/cancelada | Carga atual correta e versão anterior/motivo preservados; duplicidade real detectada |
| T10 | Mesmo conjunto de aulas nas duas áreas | Totais iguais para escopo equivalente; previsão/saldo e unidades identificados |
| T11 | V1=4, V2=7, V3=10, REC=8; depois REC=3 | MP=7; MF=(8+7+10)/3 na primeira situação e 7 na segunda, conforme política; vazio/0/NC/SN distintos |
| T12 | Período com AV/REC pendente; fechar e tentar editar/importar | Exigir regularização/ciência/ata; bloquear escrita depois; reabrir exige motivo e preserva ata |
| T13 | Lista filtrada com mais de uma página; imprimir e exportar | Impressão inclui todos os resultados previstos pelo filtro, identifica busca adicional; exportação usa escopo declarado e não apenas DOM visível |
| T14 | Algoritmo trimestral e outro ano bimestral/semestral | Não alterar 2026; não assumir pesos/meta/final de nova política; casos sem regra ficam para configuração |
| T15 | Migração/backup com notas, SN/NC, justificativas, logos e acompanhamento | Totais e valores preservados, conflitos revisados e retorno/restauração demonstrados |
| T16 | Professor A, professor B e coordenação de duas escolas; consultar IDs diretamente | Recusar leitura/escrita/relatório/exportação fora do escopo no servidor, inclusive acesso por URL/API e após retirada de permissão |

Ampliar T11 com empate na menor nota, REC igual à menor, arredondamento/truncamento, avaliação ausente e média manual importada. Não tratar aprovação como consequência automática do teste numérico.

### Critério geral de pronto

Especificação pertinente atualizada; decisão aberta impeditiva resolvida; percurso implementado sem perder dados; verificações necessárias passam; navegação/responsividade pertinentes conferidas; backup/importação/exportação continuam compatíveis ou migração documentada; resultado registrado com limites reais. Só então marcar a tarefa como concluída.

### Reutilização das verificações atuais

O repositório possui testes do JavaScript do HTML em DOM simulado. Exemplos de grupos a preservar: recuperação/pontos, disciplinas/turmas, comparativos, avaliações, pendências/filtros/agrupamento, fechamento, consulta portátil e layout. Os nomes/caminhos efetivos devem ser conferidos ao iniciar a tarefa; não declarar teste aprovado sem executá-lo.

No diário/cadastros, acrescentar testes de domínio e persistência reais, não apenas comparação de markup. Na fase de servidor, testar transações, concorrência e autorização direta. Este pacote documental foi revisado estruturalmente; não equivale a execução futura de T01–T16.

### Registro de entregas

B01 e B02 foram implementadas em [E1 — Áreas e navegação](../entregas/e1-areas-e-navegacao.md). A entrega registra verificações de alternância/preservação e navegação, incluindo o limite de conferência visual móvel. B03 e B04 foram implementadas em [E2a — Cadastros acadêmicos](../entregas/e2a-cadastros.md). B05–B07 foram implementadas em [E2 — Cadastros acadêmicos e pessoas](../entregas/e2a-cadastros.md). B08–B10 foram implementadas em [E3 — Diário de aulas](../entregas/e3-diario-de-aulas.md). B11–B16 continuam planejadas.


---

## Decisões, questões abertas e rastreabilidade

### Registro de decisões arquiteturais e de produto

**Contexto histórico v0.2.** C e P descrevem o estado dessa versão. Em referências externas, usar LEG-ADR e LEG-Q. Para o novo produto, a sequência do [plano](../planos/plano-inicial.md#etapas) prevalece sobre LEG-ADR-01 e LEG-ADR-02. A tecnologia permanece aberta. Consulte a [conciliação de pendências](../revisao-lacunas-pedagogicas.md#conciliação-das-questões-históricas) antes de reabrir uma pergunta.

| ID | Estado | Decisão/direção | Motivo e consequência |
|---|---|---|---|
| ADR-01 | C | Evoluir o projeto existente | Preserva boletins, cálculos e fluxos; exige compatibilidade e migração em vez de descarte |
| ADR-02 | C | Criar áreas antes de usuários | Proprietário acessa tudo; seleção não é autenticação |
| ADR-03 | P | Monólito modular e motor de notas compartilhado | Reduz duplicação; muda organização por módulos/casos de uso, sem serviços independentes prematuros |
| ADR-04 | A | Escolher rota de backend antes de banco/API | Sites/Worker ou Python/Django com hospedagem compatível; não implementar duas rotas paralelas |
| ADR-05 | P | IDs estáveis, matrícula e oferta independentes | Evita confusão de pessoas e perda de histórico entre anos/turmas |
| ADR-06 | C | Preservar regras do Algoritmo e aprovação manual | Não inventar política de final nem substituir médias importadas por suposição |
| ADR-07 | P | Política acadêmica versionada | Configuração nova não deve alterar resultados históricos fechados |
| ADR-08 | P | Diário distingue previsão e realização | Evita contar calendário como aula efetivamente ministrada |
| ADR-09 | C | Coordenação administra escola; professor atua em seus vínculos | Responsabilidade funcional; filtragem/autorizações reais entram no servidor na fase de usuários |
| ADR-10 | P | Banco central como fonte na fase multiusuário | Navegador passa a cache/rascunho/snapshot; sincronização offline é escopo separado |
| ADR-11 | C/P | Interface mais limpa, conforme direção acordada | C: reduzir repetição/rolagem e preservar informação. P: composição visual e mecanismos descritos em UI-01 a UI-10 |

C = confirmado; P = proposto; A = aberto. Uma ADR proposta não é implementação aprovada nem decisão institucional.

### Questões abertas e quando resolvê-las

| ID | Questão | Quem define | Momento limite | Comportamento até lá |
|---|---|---|---|---|
| Q01 | Regras após PF e critérios de SF | Proprietário com regra da escola | Antes de qualquer cálculo de final | Campos manuais, sem aprovação automática |
| Q02 | Presença/faltas por aluno | Proprietário/coordenação | Antes de incluir frequência | Diário apenas de conteúdo e realização |
| Q03 | Conferência/fechamento do diário e correção posterior | Proprietário/coordenação | Antes de bloquear/certificar diário | Histórico de correção; fechamento de notas não certifica aulas |
| Q04 | Visibilidade de dados de responsáveis e pareceres entre funções | Proprietário/coordenação | Antes de conceder acessos reais | Somente proprietário; não expor dados por mera existência do cadastro |
| Q05 | Quem convida/concede acesso e poderes da direção/coordenações | Proprietário | Antes de E6 | Proprietário único; matriz funcional é proposta |
| Q06 | Política de notas de novas escolas e formatos | Cada escola, registrada pelo proprietário | Antes de ativar seus cálculos | Não copiar referência/pesos/meta/REC/final do Algoritmo automaticamente |
| Q07 | Aproveitamento de notas na transferência | Escola | Antes de copiar resultados entre matrículas | Preservar origem e exigir revisão |
| Q08 | Co-docência, substituição e horários do diário | Proprietário/coordenação | Antes de impor restrições de vínculos | Modelo admite vigência e autoria; não proibir sobreposição global sem regra |
| Q09 | Backend, hospedagem e autenticação | Proprietário com avaliação técnica | Antes de implementar banco/API | Preservar publicação estática e especificações independentes da stack |
| Q10 | Rotina/retenção de backup, recuperação e disponibilidade | Proprietário/operação | Antes de produção multiusuário | Backups atuais e teste de migração; sem promessas de disponibilidade |
| Q11 | Justificativas aceitas para reposição/dispensa e prazos | Escola | Antes de automatizar decisões de reposição | Registro manual de decisão; sem inferir direito por nota baixa ou ausência |
| Q12 | Documentos institucionais/validações obrigatórias de cadastro | Escola | Antes de tornar novos campos impeditivos | Coletar dados necessários; não exigir CPF/documentos não solicitados |

Decisões abertas de etapas futuras não bloqueiam E1. Elapsed time, documentação entregue ou silêncio não são confirmação de regra.

### Matriz de rastreabilidade

| Necessidade | Requisitos/especificação | Entrega | Aceitação |
|---|---|---|---|
| Separar coordenação/professor sem dois sistemas | AREA-01 a AREA-05; ARQ-01 | B01/B02 | T01/T02; ACE-01 |
| Melhorar menu, cabeçalho, rodapé e contexto | UI-01 a UI-10; NFR-01 a NFR-03 | B02 | T02; REL-02/03 |
| Cadastros por escola/ano | CAD-01/02; DAT-01/02 | B03/B04 | T03/T04 |
| Professor ligado a turma e disciplina | CAD-03; VinculoDocente | B05 | T05; ACE-04 |
| Alunos, responsáveis e matrículas sem perda de histórico | CAD-04 a CAD-07; DAT-01/05 | B06/B07 | T06/T07; ACE-02/03/05 |
| Lançar aulas e acompanhar carga | DIA-01 a DIA-08; Encontro/UnidadeAula | B08/B09/B10 | T08/T09/T10; ACE-06 |
| Conservar cálculos e distinguir registros | NOT-01 a NOT-10 | B11 | T11; ACE-07/08 |
| Pendências e fechamento com ata | FEC-01 a FEC-06; REL-07 | B12 | T12; ACE-09 |
| Relatórios pertinentes por área | REL-01 a REL-06 | B13 | T10/T13; ACE-10 |
| Novos calendários/períodos sem alterar 2026 | CAD-01; política versionada; Q06 | B14 | T14 |
| Migrar preservando origem e acompanhamento | MIG-01 a MIG-07; NFR-04/05 | B15 | T15; ACE-12 |
| Acesso real por escola e vínculo | ARQ-05 a ARQ-09; matriz funcional | B16 | T16; ACE-11 |

### Gestão de mudanças da especificação

1. Registrar pedido e objetivo, diferenciando erro de mudança de regra.
2. Identificar requisitos, entidades, relatórios e dados históricos afetados.
3. Marcar decisão como proposta/aberta/confirmada com sua origem.
4. Atualizar critérios e tarefa correspondente antes de implementar.
5. Verificar impacto em importação, backup, impressão, encerramento e futura autorização.
6. Registrar entrega e evidência; não alterar retrospectivamente política histórica só para acomodar uma tela.

### Riscos e controles práticos

Confusão entre área e permissão: identificar modo proprietário e não disponibilizar dados a profissionais antes do servidor autorizar. Colisão de IDs e homônimos: mapear legado por contexto e revisar correspondências. Recalcular boletim sem autorização: separar originais, trabalho e derivados. Duplicar cadastro antigo/novo: usar adaptador e fonte única de edição. Confundir aula e dia: unidades e minutos separados de datas. Alterar ano encerrado: política versionada e reabertura rastreável. Mudança de tecnologia sem benefício: entregar um percurso útil por etapa e decidir backend antes da migração central.
