# Castilho Gestão Escolar

> **Planejamento do novo produto.** Comece pelo [índice documental](docs/README.md) e pela [auditoria de 17/12/2026](docs/auditoria-documental.md). O restante deste arquivo descreve o aplicativo anterior, usado como referência de ideias.

> Para começar a desenvolver, consulte o [guia de desenvolvimento](docs/DESENVOLVIMENTO.md). Este README também contém registros históricos de versões: confirme o estado atual no código e nas entregas antes de assumir que uma descrição antiga continua válida.

Painel privado, estático e editável, com quatro turmas de 2026: 9º ano do Ensino Fundamental (26 alunos/19 disciplinas), 1º ano do Ensino Médio (45/23), 2º ano do Ensino Médio (51/23) e 3º ano do Ensino Médio (38/22). Total: 160 matrículas nas listas atuais. O HTML portátil funciona offline. A evolução para cadastros acadêmicos completos, diário de aulas e áreas de trabalho está especificada em `docs/projeto/`; ainda não é implementação dessas funções.

## Organização

O seletor de disciplina altera o contexto das notas, gráficos, filtros, histórico, regras e parecer. Somente a tabela e os gráficos da seleção atual são renderizados. A ficha de cada aluno apresenta também as três MF, soma anual, faltantes, MFP, situação e existência de parecer das 23 disciplinas, com navegação para edição e impressão de um relatório conjunto.

Física I mantém a configuração previamente confirmada: média de três AV e REC substituindo uma única menor AV, somente quando melhora. Os empates substituem apenas uma nota. As outras disciplinas começam em modo manual, preservando as médias importadas; suas regras podem ser ativadas individualmente. A referência é 7,0 e a soma anual das três MF tem meta de 21. PF, MFG e SF continuam manuais, sem decisão automática de aprovação. Vazio não é zero.

## Origem histórica do boletim inicial e revisão

Dados extraídos das 45 páginas do boletim de 04/12/2026: nomes, disciplina e notas. Nenhum CPF, nascimento ou dado de responsável foi incorporado. Cada página fornece 23 linhas de 22 campos de notas/situação, totalizando 1.035 vínculos aluno/disciplina.

A nova versão do PDF do 1º ano corrigiu alguns valores de origem: há agora 8 campos fora de 0 a 10. A revisão de origem é calculada por turma e não presume que os problemas antigos permaneçam nos boletins atualizados. A existência desses valores foi conferida visualmente nas páginas 10, 12 e 20. Não foram corrigidos por suposição: os originais permanecem incorporados e os campos de trabalho correspondentes começam vazios. A área Revisão do boletim mostra o valor original, o campo e o valor atual, com link para revisão. Os campos vazios não entram como zero nos gráficos.

## Persistência e migração

As notas são locais ao navegador e dispositivo, sem sincronização com servidor ou sistema escolar. A coleção completa usa uma chave nova de localStorage; a chave antiga de Física I é lida para migração e preservada. Cada disciplina mantém esquema, configuração, histórico e timestamp próprios. O carregamento combina cópias locais/incorporadas por disciplina, conservando as mais recentes.

JSON e HTML exportam todas as disciplinas, regras, notas e pareceres. A restauração valida a coleção inteira antes de aplicá-la. Backups antigos no formato dan-fisica-editavel substituem somente Física I, mantendo as demais disciplinas. Cópias multidisciplinares substituem a coleção inteira após a confirmação explícita na interface. O lembrete registra a geração de JSON/HTML; isso não comprova que o download foi salvo.

## Acompanhamento e saída

Há distribuição por faixas de médias, comparação pareada antes/depois da REC, mapa de AV/MF, pendências de notas e pareceres, evolução individual e projeção para 21 pontos. A projeção usa apenas MF informadas e divide o restante pelas MF pendentes, arredondando para cima no centésimo. Não presume que um trimestre pendente seja futuro, não aplica prova final e não decide aprovação.

A soma trimestral reúne as três AV após a REC aplicável, sem contar REC como quarta avaliação nem somar as médias novamente. A soma anual reúne as três MF e os faltantes são máximo(0,21−total). Somas incompletas são parciais.

CSV da disciplina inclui notas, pontos, projeção e parecer. CSV de todas inclui uma linha por aluno/disciplina dos alunos filtrados. Há impressão por trimestre, anual, análises, disciplina individual e resumo multidisciplinar do aluno com os pareceres preenchidos.

## Validação

Execute:

- `node tests/test-recovery.cjs`
- `node tests/test-points.cjs`
- `node tests/analytics.cjs`
- `node tests/subjects.cjs`

Os testes executam o JavaScript real do HTML em DOM simulado. Cobrem cálculos, campos vazios e zero, validação, importação das 23 disciplinas, separação de dados, migração, erros de origem, backups, CSV e impressão. A troca de disciplinas, a ficha conjunta, os gráficos e a separação de pareceres também foram conferidos no navegador na prévia.

Identidade visual: Software Castilho, subtítulo Controle docente. Rodapé de tela e relatórios: Elaborado pelo Professor Daniel Castilho · 2026–2029. O período da assinatura é separado do ano letivo dos dados, que permanece 2026.

## Comparação entre disciplinas e conselho

A aba Comparar disciplinas possui período próprio (ano/MFP ou trimestre/MF), busca de alunos e ordenação. Calcula média, mediana, quantidade e percentual abaixo de 7, quantidade de médias informadas/pendentes e pendências de AV/MF. O denominador percentual inclui apenas médias numéricas; zero é válido, vazio não é zero e grupo vazio não produz média zero. O gráfico usa escala de 0 a 10 com referência em 7. O ano inclui uma matriz de médias trimestrais e variação média do 1º ao 3º apenas para alunos com ambas as MF. Isso evita atribuir mudanças do grupo a uma evolução individual. Há lista de alunos por quantidade de disciplinas abaixo de 7, com os respectivos valores e navegação para a disciplina. Impressão e CSV usam o mesmo período e busca.

A ficha individual reúne evidências para conselho: disciplinas na referência, abaixo de 7 ou com MFP pendente, melhora/queda no par de MF do 1º e 3º trimestre e persistência de MF abaixo de 7 nos três trimestres completos. A síntese pedagógica geral é manual e distinta dos pareceres por disciplina. Nenhum campo decide aprovação automaticamente.

Intervenções são registros explícitos por aluno: data, disciplina ou acompanhamento geral, trimestre/ano, situação, ação, objetivo, resultado observado e próxima revisão opcional. É possível criar, editar e excluir com confirmação. Há até 200 registros por aluno. A edição da síntese é salva ao digitar; a intervenção exige Salvar intervenção. Formulário alterado bloqueia navegação/exportação até ser salvo ou cancelado. A evolução de notas não é apresentada como efeito causal da intervenção.

O campo opcional support da coleção preserva compatibilidade com backups anteriores. Contém síntese/intervenções e timestamp por aluno; merges de cópia local e HTML mantêm os registros mais recentes individualmente. O backup JSON/HTML inclui o acompanhamento; o indicador de cópia desatualizada considera alterações desses campos. Restauração valida todos os registros antes de aplicar; uma cópia antiga de Física I não apaga o acompanhamento geral.

Validação adicional: `node tests/comparison.cjs`.

## Gráficos por avaliação

Análises da turma e Comparar disciplinas agora incluem V1/AV1, V2/AV2, V3/AV3, MP e MF. As AV são as notas lançadas, sem aplicar REC como substituição no gráfico; MP/MF são os campos de trabalho, respeitando edição manual e regras da disciplina. O comparativo permite uma série ou as cinco juntas, com escala comum de 0 a 10 e referência em 7. A análise local também possui distribuição por faixas para um campo selecionado e tabela com média, mediana, informadas, ausentes, excluídas pelo filtro e abaixo de 7.

No trimestre cada aluno corresponde a um registro. No ano cada aluno/trimestre é um registro, até três por aluno; a média agregada dessas notas não é a MFP anual. Sem filtro completo, cada campo usa seus valores numéricos informados e os grupos podem ser diferentes. O filtro completo inclui apenas registros com os cinco campos numéricos, garantindo o mesmo grupo nos cinco gráficos. A contagem de ausências sempre considera a base original. Excluídas são notas existentes que não entraram pelo filtro completo. Notas usadas + ausentes + excluídas = tamanho da base, para cada campo. Zero é válido. Percentuais usam somente as notas utilizadas.

Os gráficos e tabelas são incluídos na impressão das análises e do comparativo; CSV específico exporta os indicadores e faixas. Busca e período seguem os controles de cada aba. Nenhuma nota, parecer, intervenção ou configuração de cálculo é alterada pelos gráficos. Os filtros dos gráficos são controles de visualização, não dados escolares persistidos.

Validação dos gráficos: `node tests/assessments.cjs` verifica os cinco campos, coortes completas, notas ausentes/zero/excluídas, agregação anual, faixas, fontes inválidas, filtros, impressão e CSV.

## Turmas e importação de boletins

O seletor Turma e ano letivo muda o contexto de todos os dados, filtros, listas, contagens, gráficos e relatórios. Os nomes de turma e quantidades são dinâmicos. O 2º ano poderá ser adicionado pelo importador quando seu boletim estiver disponível; não é necessário alterar o código.

A importação aceita PDFs textuais no modelo Algoritmo (um aluno por página; 3 trimestres com AV1/AV2/AV3/MP/REC/MF; anuais MFP/PF/MFG/SF) e JSON castilho-notas versão 1. O leitor PDF.js e seu worker estão incorporados em base64 para permitir uso sem CDN e no HTML baixado. A licença Apache 2.0 está em PDFJS-LICENSE.txt. O PDF é processado no navegador; não há envio para extração externa. PDF escaneado, criptografado sem senha, turmas mistas, linhas com quantidade de campos diferente ou nomes repetidos sem identificação são recusados antes de aplicar qualquer nota.

A prévia mostra alunos, disciplinas, alterações e inconsistências. Nada é alterado antes de Confirmar importação. A correspondência usa nome completo normalizado; reordenação das páginas não muda o vínculo do aluno. Homônimos são recusados para revisão. Novos alunos recebem identificadores sem colisão; alunos e disciplinas ausentes no arquivo são mantidos. O arquivo de origem e suas inconsistências ficam preservados no catálogo. Valores fora de 0 a 10 não substituem nota válida existente. Por padrão, campos vazios mantêm a nota atual; uma opção explícita permite limpá-los. Zero é atualizado normalmente. Disciplinas com cálculo automático respeitam sua configuração; as demais mantêm as médias do arquivo.

O JSON de notas contém apenas metadados de turma, cadastro de nomes, disciplinas e notas. Não contém CPF, nascimento, responsável, pareceres, intervenções nem sínteses. Turmas novas começam com textos vazios; atualizações preservam os textos e acompanhamentos existentes. Use Baixar notas para importar (JSON) para enviar os dados a outro programa; use Backup de todas as turmas para preservar também os registros docentes. São formatos distintos.

A coleção local usa castilho-turmas-v1 e mantém catálogos e livros por turma. As chaves antigas são lidas na primeira migração e preservadas. Backups antigos continuam restauráveis na turma correta; um backup de Física I não afeta outras disciplinas ou turmas. JSON e HTML de backup agora incluem todas as turmas e os catálogos de importação.

Validações adicionais: node tests/classes.cjs. Testes reais do leitor: defina PDFJS_MODULE para pdfjs-dist/legacy/build/pdf.mjs e execute node tests/pdf-fixtures.cjs com os dois PDFs do usuário. Os 71 boletins individuais são comparados célula a célula com uma extração independente em Python.

## Pendências gerais e modelo CSV de importação

A aba Pendências gerais reúne todas as disciplinas da turma ativa, sem depender da disciplina do diário. Há filtros de período (anual ou trimestre), aluno, disciplina e avaliação. Por padrão inclui V1, V2, V3, MP e MF trimestrais e MFP anual; MP e MFP podem ser excluídas explicitamente. REC, PF, MFG e SF são opcionais e não geram pendências obrigatórias. Zero é válido. Cada campo sem nota é uma pendência, com turma/ano, nome do aluno, disciplina, trimestre (ou Anual para MFP), avaliação e motivo. O painel separa contagem de campos, alunos e disciplinas; médias ausentes em decorrência de avaliações ausentes continuam sendo campos distintos.

O relatório de impressão e o CSV usam a lista completa dos filtros escolhidos, sem truncamento ou influência da busca/filtros da disciplina. A tabela tem cabeçalho repetido e evita dividir uma linha entre páginas. A impressão anual identifica o trimestre de cada avaliação e mantém MFP como campo anual. A síntese por disciplina e o gráfico de campos pendentes usam os mesmos registros da lista detalhada.

O importador aceita CSV no mesmo botão de PDF/JSON. O modelo vazio traz o cabeçalho; CSV da turma para editar traz uma linha por aluno/disciplina/trimestre com notas atuais. Cabeçalhos obrigatórios: Turma, Ano, Aluno, Disciplina, Trimestre. Campos de notas: V1/V2/V3 (aliases AV1/AV2/AV3), MP, REC, MF, MFP, PF, MFG, SF. CSV de relatório não é um modelo de importação. Um arquivo contém uma turma e ano; trimestre deve ser 1, 2 ou 3. Separador padrão ponto e vírgula, UTF-8 com BOM, vírgula decimal aceita; o leitor também reconhece CSV com vírgulas ou tabulação e aspas com escapes ou quebras de linha.

Duplicatas aluno/disciplina/trimestre, valores fora de 0–10, colunas desconhecidas, trimestres inválidos e anuais conflitantes são recusados antes de alteração. Repetições anuais iguais são aceitas; campos anuais vazios não apagam valores não vazios encontrados em outra linha do mesmo arquivo. Colunas omitidas em atualização parcial são preservadas. Campos presentes e vazios seguem a opção da prévia: manter por padrão, limpar somente se escolhido. Textos docentes e acompanhamentos nunca são importados por CSV.

Teste adicional: node tests/pending-csv.cjs.

## Boletim do 2º ano

O PDF boletim-6-2-ano-ensino-medio-2026.pdf acrescentou 51 alunos e 23 disciplinas (25.806 campos de notas/situação). Há 18 campos numéricos fora da escala de 0 a 10, preservados no original e sinalizados para revisão; campos de trabalho correspondentes começam vazios. Novas turmas fornecidas junto à atualização são incluídas em coleções locais antigas apenas quando ainda não existem, sem sobrescrever notas ou textos docentes.

## Evolução para gestão acadêmica

A [documentação do projeto](docs/projeto/README.md) descreve a evolução planejada para áreas de Coordenação/Professor, cadastros, diário de aulas e acesso futuro. A [leitura consolidada](docs/projeto/ESPECIFICACAO_COMPLETA.md) reúne os requisitos e critérios. Documentação de recursos futuros não significa que já estão implementados.

## Áreas de trabalho — E1

A tela inicial permite escolher Coordenação ou Professor. Ambas são modos de trabalho do proprietário, com acesso completo, sem autenticação própria por profissional. O menu pode ser recolhido; origem e informações de cópias ficam em Sobre e origem dos dados. Cadastros e diário continuam em planejamento. Veja a [entrega E1](docs/entregas/e1-areas-e-navegacao.md).

Verificação: `node tests/work-areas.cjs`, além dos testes acadêmicos e de consulta existentes.
