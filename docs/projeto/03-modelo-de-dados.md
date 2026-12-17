# Modelo de dados e ciclo de vida

Modelo lógico proposto, independente do banco/linguagem. Não é um esquema SQL instalado. Escolher representação física e migrações na etapa arquitetural correspondente.

## Identidade e escopo

**Nota de conciliação de 17/12/2026.** Neste modelo histórico, Matricula reúne aluno, turma e vigência. Corresponde à enturmação no [glossário do produto](../constitution.md#2-glossário). Na [regra de numeração vigente](../decisoes-pedagogicas.md#número-de-matrícula-do-aluno), a troca de turma preserva o número institucional. Esta distinção de vocabulário não altera dados ou formatos.

DAT-01 — Usar ID estável opaco para cada entidade. Nome, número da chamada e posição na lista são atributos, nunca chaves globais.
DAT-02 — Todos os registros institucionais pertencem a uma escola. Referências entre turma, oferta, aluno/matrícula e docente precisam respeitar essa escola.
DAT-03 — Datas acadêmicas são datas locais; instantes de auditoria são timestamps com fuso/UTC na persistência e exibição local. Não deslocar a data da aula por conversão de timestamp.
DAT-04 — Quantidades são inteiras positivas; duração em minutos é positiva quando informada. Nota usa representação decimal e política explícita; evitar mudança de resultado por ponto flutuante na migração.
DAT-05 — Campos desconhecidos do legado ficam nulos com estado de conferência; não gerar informação biográfica, contatos, vigência ou autoria fictícia.

## Dicionário principal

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

## Relações essenciais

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

## Pessoas em mais de uma escola

P: manter escopo institucional explícito em alunos/professores na primeira modelagem. Não juntar cadastros entre escolas por nome ou contato. Cada profissional tem uma conta e um login distintos por instituição. A conta reúne somente as funções exercidas naquela instituição. A autenticação, a administração dos vínculos e permissões e a revogação de acesso são independentes entre instituições. Ver [conta por instituição e múltiplas funções](../decisoes-pedagogicas.md#conta-por-instituição-e-múltiplas-funções).

## Resultados e médias

O resultado atual terá situação sem registro, nota, NC ou SN. NC requer zero; SN requer nota nula e justificativa/responsável. Para matrícula sem obrigação de realizar a avaliação, guardar aplicabilidade com motivo/decisão, sem criar resultado zero. Essa aplicabilidade não muda retroativamente a política do legado sem revisão.

MP, MF, pontos e MFP calculados devem registrar a versão da política usada. Na migração, preservar separadamente média informada pelo boletim ou pelo operador e valor derivado. Diferenças são itens de revisão, não autorização para substituir o boletim.

Não impor fórmula geral de MFP/REC/final a todos os anos e escolas. O Algoritmo de 2026 mantém três trimestres, referência 7 e meta 21. Bimestres e semestres são suportes futuros, com política a definir antes de calcular.

## Ciclo de vida e exclusão

- Escola, disciplina, pessoa e turma: inativação preserva histórico; exclusão de registro já referenciado não é fluxo comum.
- Vínculo docente: encerramento com vigência; notas antigas mantêm autor/vínculo original.
- Matrícula: ativa, transferida, cancelada ou concluída. Situação cadastral da pessoa é independente.
- Aula: rascunho/prevista/ministrada/cancelada propostos; edição não apaga a versão anterior de um lançamento efetivo.
- Fechamento: sucessão de eventos fechar/reabrir; o estado atual deriva da sequência válida.
- Importação: preparada, em revisão, aplicada ou rejeitada; repetir o mesmo lote não pode duplicar cadastros/resultados.

## Restrições futuras de banco

P: índices de listagem por escola/ano/turma/oferta/período; chaves estrangeiras consistentes; unicidade da matrícula equivalente, oferta equivalente e resultado atual por avaliação. Co-docência, períodos especiais e múltiplas matrículas exigem regra explícita antes de impor proibições globais de sobreposição.

No servidor, resultados/auditoria e fechamento/decisões devem gravar atomicamente. Versão de registro/revisão detecta conflito entre duas edições. O banco central será fonte oficial de trabalho; snapshots e cache local indicam a sua data e não a substituem silenciosamente.
