# Requisitos funcionais e regras acadêmicas

Os IDs originais CAD, DIA, NOT e FEC remetem à [especificação-base](../specs/gestao-academica.md). Aqui são detalhados campos, validações e comportamentos para implementação. Requisitos novos têm IDs próprios. Estado: especificados, não implementados por este pacote documental.

## Áreas e seleção de contexto

| ID | Requisito | Critério observável |
|---|---|---|
| AREA-01 | Entrada com Coordenação e Professor | Ambas acessíveis ao proprietário; a área selecionada é identificada no cabeçalho |
| AREA-02 | Alternar área mantendo dados | Notas, políticas, pareceres e fechamentos coincidem antes/depois |
| AREA-03 | Contexto único | Escola, ano, turma, disciplina e período aparecem somente quando pertinentes à tela |
| AREA-04 | Professor sem vínculos | Mostrar estado vazio e caminho para cadastrar/atribuir docente; não inferir turmas pelo nome |
| AREA-05 | Seleção docente no modo proprietário | Identificar o professor cujo trabalho está sendo consultado, sem simular login ou atribuir-lhe autoria autenticada |

## Cadastros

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

## Diário de aulas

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

## Avaliações, notas e reposições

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

## Conferência e fechamento

FEC-01 a FEC-06: conservar fechamento de notas por turma/período, prévia de totais, responsável, justificativa, ciência, regularização explícita, ata e reabertura justificada.

P: enviar para conferência é uma indicação do professor, não fechamento nem aprovação automática. Não bloquear lançamentos só porque o professor sinalizou conferência sem definir esse comportamento.

No fechamento, aplicar a regra existente de SN/NC confirmada pelo operador; registros complementares derivados de recálculo precisam constar na ata. Período fechado não aceita edição nem importação sobre as notas até reabertura. O histórico não some quando as pendências operacionais deixam de aparecer.

Fechamento de notas não certifica nem bloqueia automaticamente o novo diário. A regra de encerramento do diário está aberta.

## Relatórios e intercâmbio

REL-01 — Mesma regra e mesma base produzem os mesmos valores nas duas áreas; o escopo define quais registros são acessíveis.
REL-02 — Mostrar escola, ano, turma/disciplinas, período, filtros, data e quantidade de registros usados; ausentes não entram como zero estatístico.
REL-03 — Relatório impresso inclui todos os resultados do filtro, sem limite da página da tabela.
REL-04 — Preservar JSON/CSV/Excel/PDF/HTML conforme capacidades atuais. Distinguir backup completo, exportação de notas, relatório e fotografia para consulta.
REL-05 — Nova versão de backup incorpora cadastros/vínculos/diário sem perder legado; exportação de notas não promete transportar todo o cadastro.
REL-06 — No modo multiusuário, aplicar o escopo também aos arquivos exportados; não apenas às linhas visíveis.
REL-07 — Resumo geral de pendências por turma e trimestre aparece na visão anual conforme decisão existente. Média indisponível continua informativa.

## Requisitos de qualidade

NFR-01 — Operar por teclado com foco visível; rótulos textuais e mensagens de validação junto ao campo; cor não é o único indicador.
NFR-02 — Adaptar menu/filtros a telas pequenas; tabelas podem rolar internamente sem alargar toda a página.
NFR-03 — Preservar busca, ordenação, página e contexto ao abrir/fechar detalhes. Uma busca só da tabela deve ser diferenciada do filtro que alimenta os indicadores.
NFR-04 — Aplicar importação/restauração de modo atômico após prévia; erro não deixa a coleção parcialmente substituída.
NFR-05 — Futuro servidor deve detectar concorrência, garantir integridade e auditar a mesma transação que altera o dado.
NFR-06 — Medir desempenho usando base sintética comparável às quatro turmas e testar volumes maiores antes de definir limites de produto. Não prometer escala com base apenas no protótipo local.
NFR-07 — Dados de demonstração e cenários de teste são fictícios; não colocar dados pessoais reais em exemplos, logs ou capturas públicas.
