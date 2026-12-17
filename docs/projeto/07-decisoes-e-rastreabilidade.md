# Decisões, questões abertas e rastreabilidade

## Registro de decisões arquiteturais e de produto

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

## Questões abertas e quando resolvê-las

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

## Matriz de rastreabilidade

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

## Gestão de mudanças da especificação

1. Registrar pedido e objetivo, diferenciando erro de mudança de regra.
2. Identificar requisitos, entidades, relatórios e dados históricos afetados.
3. Marcar decisão como proposta/aberta/confirmada com sua origem.
4. Atualizar critérios e tarefa correspondente antes de implementar.
5. Verificar impacto em importação, backup, impressão, encerramento e futura autorização.
6. Registrar entrega e evidência; não alterar retrospectivamente política histórica só para acomodar uma tela.

## Riscos e controles práticos

Confusão entre área e permissão: identificar modo proprietário e não disponibilizar dados a profissionais antes do servidor autorizar. Colisão de IDs e homônimos: mapear legado por contexto e revisar correspondências. Recalcular boletim sem autorização: separar originais, trabalho e derivados. Duplicar cadastro antigo/novo: usar adaptador e fonte única de edição. Confundir aula e dia: unidades e minutos separados de datas. Alterar ano encerrado: política versionada e reabertura rastreável. Mudança de tecnologia sem benefício: entregar um percurso útil por etapa e decidir backend antes da migração central.
