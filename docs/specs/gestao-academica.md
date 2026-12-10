# Castilho Gestão Escolar — Especificação de evolução acadêmica

Versão: 0.1 · Estado: proposta para orientar implementação incremental.
Base inspecionada: publicação 25, commit 26de27c74880c7be50f0daeaeb727d3d7353bba1.

## 1. Objetivo e decisões já acordadas

Evoluir o acompanhamento de boletins para um software de gestão acadêmica: cadastros, diário de aulas, avaliações, notas e relatórios. Professores trabalham com suas turmas e disciplinas; a coordenação acompanha e administra os registros da própria escola. O proprietário administra todas as escolas que vier a cadastrar.

Não recomeçar o produto. Preservar o Algoritmo, seus dados, regras, relatórios, pareceres, intervenções e histórico. Criar as áreas de Coordenação e Professor primeiro, enquanto Daniel continua como único usuário autorizado a acessar todos os dados. Escolher uma área muda a experiência de navegação; não cria autenticação ou isolamento de informações.

As responsabilidades propostas neste documento são especificações para as etapas futuras; não significam que os cadastros, vínculos, diário, servidor ou permissões já foram implementados.

## 2. Estado atual verificado

- Site estático HTML, CSS e JavaScript, com notas originais incorporadas e trabalho salvo no navegador.
- Backup JSON e HTML portátil editável ou somente consulta; importação com revisão, modelos e exportações.
- Turmas, listas de alunos e disciplinas provenientes dos boletins; não equivalem ainda a cadastros acadêmicos completos.
- Registros trimestrais AV1, AV2, AV3, MP, REC e MF; controles anuais, pareceres, intervenções e análises.
- Registros explícitos SN/NC, justificativas e reposições; fechamento de notas e reabertura com histórico local.
- Organização de tela com abas, filtros, tabelas paginadas e relatórios impressos.
- O formato atual exige três períodos. Bimestres e semestres precisam de evolução do modelo, dos cálculos e dos relatórios; não bastará mudar um rótulo.
- Ainda não existe diário de aulas, cadastro completo de professores/responsáveis, matrícula independente do aluno, API, banco central ou permissões por profissional.

## 3. Áreas e responsabilidades propostas

| Ação | Proprietário | Coordenação da escola | Professor |
|---|---|---|---|
| Criar escola e conceder acessos institucionais | Sim | Não, por padrão | Não |
| Cadastrar ano, calendário, turma e disciplina | Sim | Sim, na própria escola | Consulta pertinente |
| Cadastrar alunos, responsáveis e matrículas | Sim | Sim, na própria escola | Consulta dos alunos das suas turmas |
| Cadastrar professores e vínculos docentes | Sim | Sim, na própria escola | Consulta do próprio vínculo |
| Registrar aulas ministradas | Sim | Consulta/correção justificada | Nos próprios vínculos |
| Lançar notas e resultados de reposição/REC | Sim | Sim, com autoria e histórico | Nos próprios vínculos e períodos abertos |
| Registrar pareceres e intervenções | Sim | Sim, no escopo pedagógico | No escopo das suas turmas/disciplinas |
| Autorizar/dispensar reposição e justificar exceções institucionais | Sim | Sim | Solicitar e informar fatos |
| Fechar/reabrir períodos de notas | Sim | Sim, com justificativa | Conferir/enviar para conferência |
| Emitir relatórios | Todos | Da escola | Dos vínculos autorizados |

A matriz é uma proposta funcional inicial. Futuras funções de direção, coordenação pedagógica e administrativa serão composições de capacidades, não cópias de toda a aplicação. Um usuário poderá acumular funções e ter escopos diferentes em escolas diferentes. Coordenação de uma escola não acessará automaticamente outra escola.

No primeiro momento, todos esses fluxos serão operados pelo proprietário. Não criar contas fictícias, senhas demonstrativas ou alegação de controle de acesso real.

## 4. Modelo de domínio

| Entidade | Finalidade e relações principais |
|---|---|
| Escola | Identificador próprio, nome, logo, situação. Dono dos seus registros acadêmicos. |
| Ano letivo | Pertence à escola; datas, formato de períodos e regras versionadas. |
| Período letivo | Ordem, nome, datas e situação. Não presumir sempre três. |
| Calendário | Dias previstos, exceções, feriados/recessos e atividades letivas explicitamente configuradas. |
| Turma | Escola, ano letivo, etapa/série, identificação, turno e situação. |
| Disciplina | Cadastro reutilizável; nome/código e situação. Não confundir com sua oferta na turma. |
| Oferta de disciplina | Disciplina + turma + ano, carga prevista em aulas e minutos, regras de avaliação. |
| Professor | Identificador estável, nome, contato profissional e situação; cadastro não é uma conta de acesso. |
| Vínculo docente | Professor + oferta da disciplina + intervalo de atuação; permite múltiplas turmas/disciplinas e substituições. |
| Aluno | Identificador estável, nome completo, nascimento quando informado e situação cadastral. |
| Responsável | Pessoa vinculada ao aluno, relação, contatos necessários e indicação de responsabilidade. Sem criar login nesta etapa. |
| Matrícula | Aluno + turma/ano + datas e situação: ativa, transferida, cancelada ou concluída. Preserva o percurso escolar. |
| Aula/diário | Oferta, professor responsável, data, quantidade/duração, conteúdo, observações e situação. |
| Avaliação | Oferta + período + tipo/etapa (V1/V2/V3/REC, conforme regra), data e aplicação. |
| Resultado | Matrícula + avaliação; nota e/ou situação de registro, autoria e alterações. |
| Reposição | Avaliação de origem, necessidade, motivo, decisão, data e resultado associado; não duplica a nota na média. |
| Parecer/intervenção | Matrícula, oferta ou escopo autorizado, período, responsável e histórico. |
| Fechamento | Turma + período + escopo explícito, conferência, pendências anteriores, decisões e responsável. |
| Importação/origem | Arquivo, lote, correspondências, valores originais, conflitos e decisões de revisão. |
| Auditoria | Autor, data/hora, entidade, valor anterior/novo e motivo quando exigido. |
| Conta e vínculo institucional | Etapa futura: identidade autenticada, capacidades e escopo de escola. |

Usar identificadores estáveis. “Aluno 01” em duas turmas não identifica a mesma pessoa. Nomes normalizados podem sugerir correspondências na importação, mas não serão identidade definitiva. Homônimos precisam ser permitidos e desambiguados. Desativar um cadastro não apaga matrículas, aulas, notas ou vínculos anteriores.

## 5. Requisitos de cadastros

CAD-01 — Criar e editar escola, ano letivo, períodos e turmas; oferecer listagem com busca, ordenação e situação.
CAD-02 — Cadastrar disciplina e oferecê-la em uma ou mais turmas; definir carga de aulas e duração, sem pressupor que toda aula tem 50 minutos.
CAD-03 — Cadastrar professor e atribuir ofertas da disciplina com vigência. Trocar o responsável não apaga autoria de registros anteriores.
CAD-04 — Cadastrar aluno e responsáveis; matricular o aluno em uma turma no ano. Separar alteração cadastral de transferência/rematrícula.
CAD-05 — Aplicar inativação e vigência aos novos lançamentos, preservando consultas históricas. Pendências respeitam o período de matrícula e as avaliações aplicáveis.
CAD-06 — Impedir duplicidade de matrícula ativa equivalente e de oferta equivalente no mesmo contexto. Mudanças estruturais com registros associados exigem revisão; não oferecer exclusão silenciosa em cascata.
CAD-07 — Dados legados incompletos continuam consultáveis. Não inventar data de nascimento, contatos, professor responsável ou data de matrícula para completar campos novos.

## 6. Diário de aulas

DIA-01 — Selecionar turma/disciplina, professor do vínculo e data; informar conteúdo, quantidade de aulas, duração e observações opcionais.
DIA-02 — Diferenciar aula prevista de ministrada. Lançar como ministrada exige confirmação do registro; o calendário sozinho não comprova realização.
DIA-03 — Contar carga em aulas e minutos, separadamente dos dias de aula. Duas aulas de 50 minutos na mesma sexta-feira representam duas aulas, 100 minutos e um dia com aulas.
DIA-04 — Exibir carga prevista, ministrada e saldo por oferta/período, com a unidade de medida explícita. Exemplo: 80 aulas de 50 minutos equivalem a 4.000 minutos; não são 80 dias letivos.
DIA-05 — Evitar duplicidade por oferta/data/horário ou sequência. Permitido registrar várias aulas no mesmo dia; substituições e reposições de aulas devem ser identificadas.
DIA-06 — Informar aula cancelada/não ministrada sem contá-la na carga cumprida; cancelamentos e correções preservam o histórico.
DIA-07 — Professor consulta o seu diário e relatório; coordenação consulta todos os diários da escola, com filtros de turma, disciplina, professor e período.
DIA-08 — Datas fora do calendário ou da vigência do vínculo devem exigir conferência/justificativa em vez de gerar aula cumprida automaticamente.
DIA-09 — Frequência individual de alunos é expansão separada, a confirmar. Não gerar presença a partir de nota, cadastro ativo ou aula registrada.
DIA-10 — O fechamento atual é de notas. Não passar a bloquear ou certificar o diário silenciosamente; o fechamento/conferência do diário terá escopo e regra próprios antes de ser implantado.

## 7. Notas e regras preservadas

NOT-01 — Preservar a referência 7,0 do Algoritmo nos trimestres e no ano.
NOT-02 — MP = (V1 + V2 + V3)/3. No modo de substituição, REC melhora uma única menor AV quando é superior; MF resulta das avaliações após essa substituição. Preservar arredondamento/truncamento configurado por disciplina.
NOT-03 — Pontos anuais = MF1 + MF2 + MF3; meta 21. MFP corresponde à média das três MF, conforme regra existente. Mostrar incompletude explicitamente, sem presumir zero.
NOT-04 — Zero é nota numérica. NC significa não comparecimento confirmado com zero; SN é registro explícito sem nota, não zero. Nota vazia significa ausência de registro. Manter justificativa/responsável para as situações que os exigem.
NOT-05 — MP/MF/MFP indisponíveis não são pendências independentes. Apontar os resultados ou registros de origem que faltam.
NOT-06 — Manter a política de conferência de REC por trimestre, inclusive a dispensa de pendência por MF ≥ 7 quando configurada. Essa política não deve alterar o efeito da REC lançada no cálculo.
NOT-07 — PF, MFG e situação final continuam manuais; não inventar fórmula de final nem decidir aprovação automaticamente.
NOT-08 — Importações preservam originais e médias informadas; diferenças entre cálculo automático e boletim são apresentadas para revisão. Não recalcular todo o histórico como efeito colateral da migração.
NOT-09 — Reposição de avaliação e recuperação têm propósitos distintos. Na fase inicial, o resultado da reposição alimenta a AV de origem com sua rastreabilidade; não criar uma quarta parcela da média. Se houver nota independente de reposição, especificar antes a regra de substituição e a preservação do resultado anterior.
NOT-10 — Não aplicar as regras do Algoritmo a outra escola automaticamente. Versionar política por escola/ano/oferta quando houver exceção. Alterar uma regra futura não modifica anos encerrados.

## 8. Conferência, fechamento e auditoria

FEC-01 — Antes de fechar notas de uma turma/período, exibir totais por avaliação, justificativas e reposições e distinguir médias informativas.
FEC-02 — Exigir responsável, motivo e ciência dos totais. Regularizar cada registro ou confirmar preenchimento em lote SN/NC, conforme comportamento já existente.
FEC-03 — Preservar decisões complementares do fechamento, inclusive SN de REC decorrente de recálculo; não presumir ausência sem confirmação.
FEC-04 — Fechar suprime pendências operacionais daquele escopo e impede editar/importar notas ali até reabertura justificada. Mantém originais, registros explícitos e ata de fechamento.
FEC-05 — No modo multiusuário futuro, autoria e data serão fornecidas pelo servidor; um nome digitado no navegador não equivalerá a identidade autenticada.
FEC-06 — No servidor futuro, atualização e auditoria devem ser atômicas; em concorrência, mostrar conflito em vez de sobrescrever silenciosamente. Cópia local e consulta portátil não sincronizam automaticamente com o servidor.

## 9. Navegação e apresentação

Entrada: Coordenação ou Professor; identificação visível da área e opção de alternar. Por enquanto, ambas pertencem ao proprietário. A futura permissão de alternância depende das funções da conta.

Coordenação: Início, Turmas, Cadastros, Diários de aulas, Avaliações/notas, Pendências, Relatórios, Gestão e Regras.
Professor: Início, Minhas turmas, Diário de aulas, Avaliações/notas, Acompanhamento e Relatórios.

- Menu lateral recolhível com ícones e nomes; seleção clara e foco de teclado.
- Cabeçalho compacto, contexto único de escola/ano/turma/disciplina/período e ação principal por tela.
- Telas de cadastros separadas de lançamentos; formulários por tarefa, não uma página com todos os cadastros.
- Uma busca principal por tela; filtros adicionais recolhíveis, ativos identificados e botão de limpar.
- Tabelas com ordenação, paginação, escolha de colunas e contagem. Detalhe lateral preserva filtros e posição.
- Indicar quando a busca adicional afeta apenas a tabela, sem recalcular indicadores ou exportações acadêmicas.
- Rodapé curto com marca/autoria; origem, versão e observações em Sobre e origem dos dados.
- Grafite com tom berinjela, superfícies claras e cobre como detalhe propostos para a revisão visual. Alertas com texto além da cor.
- Em telas pequenas, menu em painel recolhível e filtros acessíveis por botão; tabela não deve alargar toda a página.
- Relatórios mostram escola, turma, disciplina/escopo, período, filtros, base usada e data; impressão não é limitada à página visível da tabela.

## 10. Relatórios propostos

| Grupo | Professor | Coordenação |
|---|---|---|
| Notas e evolução | Dos seus vínculos | Todas as ofertas da escola, inclusive comparações |
| Pendências | Avaliações/REC/reposições dos seus vínculos | Totais por turma, disciplina, avaliação e período |
| Diário | Conteúdos e carga prevista/ministrada/saldo | Acompanhamento por professor, turma e disciplina |
| Pareceres e intervenções | Escopo pedagógico autorizado | Acompanhamento da escola |
| Cadastros | Listas necessárias às suas aulas | Matrículas, vínculos, ativos/inativos e conferência cadastral |
| Fechamento | Situação e conferência dos seus registros | Atas, exceções, reaberturas e histórico |

Diferença de escopo não justifica duplicar os cálculos: mesma origem e mesma regra produzem os mesmos números nas duas áreas. Comparações não tratarão ausência de dados como desempenho zero.

## 11. Arquitetura e migração propostas

Adotar um monólito modular: um sistema com módulos bem separados, sem serviços independentes por funcionalidade nesta fase. Separar domínio acadêmico, persistência e apresentação. As duas áreas usam o mesmo motor de notas e o mesmo repositório de dados.

Primeiro: encapsular o acesso ao armazenamento atual e versionar seu formato; acrescentar campos/coleções de forma compatível. Depois: migrar de modo verificável para um banco central e uma API. Guardar o boletim original separado dos registros de trabalho e da regra que produziu cada média.

Antes da migração: exportar backup, validar leitura, criar correspondências de IDs antigos/novos e comparar resultados. Importação em prévia com totais, conflitos e registros não identificados; aplicação em lote com reversão. Não converter nomes ou IDs de posição em identidade global automaticamente.

Autenticação deve ser adiada na experiência de uso, conforme solicitado, mas escola, autoria, matrícula e vínculos já precisam existir no modelo. Antes de múltiplos profissionais acessarem dados, autorizar no servidor cada operação e cada escopo, inclusive listagens, detalhes, buscas, relatórios e exportações.

A escolha final do backend é uma decisão de implantação, não requisito para criar as áreas:
- Se o objetivo for trabalhar com Python no VS Code, Django com banco relacional é uma opção coerente com a experiência de Daniel. Exige hospedagem compatível com Python e migração planejada do front atual.
- Se a implantação continuar integralmente em Sites, o caminho de servidor suportado pelo ambiente é Worker ES module, com armazenamento compatível. Não presumir que Django roda no hosting estático ou no Worker configurado para esse projeto.
- Não construir dois backends paralelos. Decidir essa rota antes da fase de banco/API; manter as especificações funcionais independentes dessa escolha.

Django oferece grupos e permissões, mas isso não implementa automaticamente o isolamento por escola, turma ou vínculo docente; essas verificações precisam ser projetadas e testadas explicitamente.

## 12. Ordem de execução e critérios de saída

| Etapa | Entrega | Critério de conclusão |
|---|---|---|
| E0 — Especificação | Este documento, matriz, modelo e decisões abertas | Separar acordos de propostas e ligar cada entrega a critérios verificáveis |
| E1 — Áreas e estrutura visual | Entrada Coordenação/Professor; menus, cabeçalho e rodapé | Proprietário acessa tudo; alternar não muda dados; funções atuais continuam acessíveis |
| E2 — Cadastros e vínculos | Escola/ano/turma/disciplinas/professores/alunos/responsáveis/matrículas | Criar uma turma, matricular aluno e atribuir docente sem editar JSON; legados preservados |
| E3 — Diário de aulas | Lançamento, correção e resumo de carga | Duas aulas no mesmo dia contam duas aulas; conteúdo e autoria preservados; cancelada não soma |
| E4 — Integração acadêmica | Notas e pareceres por matrícula/oferta; relatórios de diário e pendências | Resultados do Algoritmo coincidem com a base; nenhuma média vira pendência independente |
| E5 — Calendário e novos formatos | Calendário por ano e períodos bimestrais/trimestrais/semestrais | Formato de um ano não altera outro; exportação e cálculo adequados ao formato escolhido |
| E6 — Banco e autenticação | Fonte central, usuários e permissões reais | Testes impedem professor A de ler/editar/exportar registros de B e de outra escola; backup restaurado com sucesso |

Etapas E1–E5 são inicialmente privadas e operadas pelo proprietário. Regras e preparação de dados para E6 começam no desenho, mas não se anuncia autenticação antes de ela existir. Cada etapa deve entregar um percurso completo de uso e ser verificada antes de avançar.

## 13. Cenários mínimos de aceitação

ACE-01 — Dado o Algoritmo importado, alternar entre áreas não altera nenhuma nota, regra, parecer ou fechamento.
ACE-02 — Dadas duas matrículas do mesmo aluno em anos diferentes, notas e relatórios de um ano não contaminam o outro.
ACE-03 — Dados dois alunos homônimos, registrar nota ou aula relacionada à turma usa identificação estável, sem juntar pessoas pelo nome.
ACE-04 — Um professor leciona Física I em duas turmas; cada oferta mantém seus alunos, aulas e notas. Troca de docente mantém autoria antiga.
ACE-05 — Transferência/inativação mantém o histórico e ajusta aplicabilidade das novas obrigações a partir da vigência definida.
ACE-06 — Aula ministrada com duas unidades de 50 minutos soma 2 aulas e 100 minutos, sem somar dois dias; cancelamento corrige a carga com rastreabilidade.
ACE-07 — V1=4, V2=7 e V3=10, REC=8: MP=7; MF=(8+7+10)/3, conforme arredondamento da disciplina. REC=3 não reduz a média original.
ACE-08 — AV vazia, AV=0, AV=NC e AV=SN permanecem situações diferentes nos lançamentos, pendências e relatórios. SN/NC justificados não reaparecem como campos vazios.
ACE-09 — Fechamento com pendências exige ação explícita, preserva ata e impede importação por cima de período fechado. Reabertura exige nova justificativa.
ACE-10 — Exportação de consulta é uma fotografia; não se apresenta como fonte central atualizada. Impressão inclui todos os resultados do filtro, não só a página atual.
ACE-11 — Na etapa multiusuário, tentativas diretas à API de turma/escola não autorizada são recusadas, mesmo sem usar o menu.
ACE-12 — Restauração e migração comprovam integridade por totais e amostras de notas, justificativas, intervenções e histórico, com possibilidade de retorno à base anterior.

## 14. Decisões a confirmar antes das respectivas etapas

- O professor pode editar aula já conferida? Até quando? A proposta é correção rastreada; eventual bloqueio exige regra própria.
- Haverá presença/faltas por aluno e diário por horário? Não incluir como obrigatório sem confirmação.
- Um coordenador fecha toda a turma ou cada disciplina separadamente? Preservar inicialmente o fechamento atual de turma/período.
- Professores podem acessar quais dados dos responsáveis? Mostrar somente os necessários ao trabalho autorizado.
- Novas escolas adotarão quais regras de avaliação, pesos, arredondamento, recuperação e final? Não copiar o Algoritmo por suposição.
- Qual backend/hospedagem será usado na etapa de múltiplos usuários? Resolver antes de implementar banco, autenticação e sincronização.

Essas decisões não impedem a organização inicial das áreas e dos cadastros. Não substituir ausência de resposta por aprovação de uma regra acadêmica nova.

## 15. Referências técnicas

- Código do projeto e manifesto de hospedagem, base registrada no início deste documento.
- Plano anterior de interface: ../../PLANO_DE_ACAO_INTERFACE.md.
- Django — autenticação, grupos e permissões: https://docs.djangoproject.com/en/5.2/topics/auth/default/.
- Django — extensão do sistema e limites de permissões por objeto: https://docs.djangoproject.com/en/5.2/topics/auth/customizing/.

As referências documentam alternativas técnicas; não fixam versão de dependência nem significam que Django foi instalado no projeto.

## Documentação detalhada

Esta especificação inicial foi detalhada no [pacote de documentação v0.2](../projeto/README.md), com requisitos por módulo, modelo de dados, fluxos, arquitetura, backlog e critérios de aceitação. As propostas continuam diferenciadas das regras confirmadas.
