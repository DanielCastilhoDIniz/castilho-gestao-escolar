# Arquitetura, migração e operação

Proposta técnica para orientar decisões; nenhum backend é instalado por esta documentação.

## Direção arquitetural

ARQ-01 — Um sistema modular e uma fonte de dados de trabalho. Coordenação e Professor reutilizam os mesmos casos de uso, motor de notas e relatórios; diferenças de navegação e escopo não criam dois produtos independentes.
ARQ-02 — Separar apresentação, casos de uso, regras acadêmicas e persistência. Encapsular o acesso atual ao navegador em um repositório/adaptador para não espalhar a dependência de localStorage nos novos módulos.
ARQ-03 — Organizar módulos de instituição/calendário, cadastros/matrículas, vínculos docentes, diário, avaliações/resultados, acompanhamento, relatórios/importação e auditoria. Contratos explícitos entre módulos; não usar a página/tabela como banco de dados.
ARQ-04 — Não extrair toda a aplicação para outro framework antes de entregar o primeiro percurso. Refatorar o necessário com testes de preservação e uma mudança de cada vez.

## Contratos de operações, sem fixar API HTTP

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

## Evolução do armazenamento local

MIG-01 — Preservar leitura de backups antigos e do seed incorporado. Versionar novos dados de cadastros e diário; não reutilizar um campo antigo para outro significado.
MIG-02 — Criar IDs e mapa de correspondência de legado, incluindo turma/dataset e número antigo, preservando originais. IDs 01 de turmas diferentes não são iguais; nomes iguais exigem revisão.
MIG-03 — Novos cadastros compartilham a origem de contexto das telas antigas por adaptador. Não manter duas listas independentes de alunos/turmas para edição simultânea.
MIG-04 — Campos biográficos/docentes ausentes continuam desconhecidos. Não fazer migração que atribui professores ou responsáveis por palpite.
MIG-05 — Fazer prévia por entidades: novos, reconhecidos, alterados, conflitantes e ignorados por período fechado. Verificar totais antes de aplicar.
MIG-06 — Guardar backup restaurável e validar resultado de migração com notas, políticas, SN/NC, justificativas, pareceres, intervenções, logos e histórico.
MIG-07 — Comparar a base de origem com a migrada sem recalcular automaticamente médias manuais. Possuir caminho documentado de retorno à base anterior.

## Entrada futura do banco central

P: migrar primeiro uma cópia de teste; validar integralmente os vínculos e amostras independentes dos resultados. Só trocar a fonte de escrita depois de comprovar o percurso cadastro → diário/notas → relatório → backup/restauração.

Depois da troca, servidor é a fonte de trabalho. A cópia local é cache/rascunho/fotografia identificada. Não mesclar silenciosamente três versões concorrentes de uma turma (seed, navegador e servidor). Sincronização offline com conflitos é expansão própria, não efeito automático da migração.

Banco deverá oferecer transações, chaves/referências consistentes e controle de revisão. Comparar versão conhecida do registro antes de salvar para evitar última edição vencer silenciosamente. Datas e autor autenticado são registrados pelo servidor; a alteração do dado e seu evento de auditoria pertencem à mesma transação.

## Alternativas de backend e hospedagem

Decisão A em ADR-04. Não haverá dois backends construídos em paralelo.

- Continuidade integral em Sites: o contrato de hospedagem inspecionado permite servidor Worker ES module e armazenamento compatível; o projeto atual ainda é estático. Verificar suporte, autenticação e persistência antes de implantar o servidor.
- Rota Python/VS Code: Django com banco relacional é uma alternativa coerente com a experiência do proprietário, mas requer hospedagem compatível com Python e conexão planejada com o front. Não presumir execução de Django no Worker/HTML atual.

Os grupos/permissões de Django não produzem automaticamente filtragem por escola, turma ou vínculo docente; autorização de objetos e consultas exige desenho explícito. Referências técnicas oficiais estão na especificação-base; não há versão de dependência escolhida neste pacote.

## Acesso e escopo na fase multiusuário

ARQ-05 — Autorizar listagem, detalhe, criação/edição, pesquisa, relatório, importação e exportação no servidor. Não bastam menus ocultos nem checagem só no carregamento inicial.
ARQ-06 — Separar cadastro profissional de conta autenticada. Vínculo institucional define escola e capacidades; vínculo docente define ofertas e vigência. Uma pessoa pode acumular funções.
ARQ-07 — Professor A não acessa oferta de B só por conhecer o ID. Coordenação da escola A não acessa dados de B. Conta inativada/permissão removida deve perder operações futuras.
ARQ-08 — Não enviar o dataset completo de todas as escolas ao navegador de um usuário com escopo limitado. A fonte incorporada e a exportação integral atuais só são adequadas ao modo proprietário autorizado.
ARQ-09 — Exportações de consulta futuras contêm apenas o escopo autorizado e sua data; o arquivo gerado pode ser copiado, portanto não é um mecanismo de revogação posterior.

## Backup, recuperação e observabilidade

Preservar mecanismos atuais até haver substituto validado. Para o banco central, especificar rotina de backup, retenção e responsável antes da produção multiusuário; simular restauração e documentar o resultado. Metas de disponibilidade e perda de dados ainda são decisões A, não promessas deste documento.

Logs operacionais identificam falha e contexto por IDs, sem despejar boletins, pareceres ou credenciais. Auditoria acadêmica é separada de log de erro. Exportações e importações devem registrar o que foi gerado/aplicado e seu escopo sem afirmar que gerar um arquivo comprova que foi salvo pelo usuário.

## Entrega incremental

Uma entrega reúne especificação, implementação limitada, verificação e registro de resultado. Documentação de recursos futuros não altera as políticas em uso. Não trocar o manifesto de hospedagem nem remover o HTML portátil na etapa de áreas/cadastros.
