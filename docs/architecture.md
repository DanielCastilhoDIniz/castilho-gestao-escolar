# Castilho Gestão Escolar — Arquitetura

Estado: **rascunho para validação**, 10/12/2026. Leia com [constitution](constitution.md) e [arquitetura observada](arquitetura/estado-e-direcao.md). O desenho futuro não está implementado.

## 1. Base atual observada

`dist/index.html` concentra interface, estilos, JavaScript e dados iniciais incorporados. O aplicativo é estático e servido pelo Live Server. Há leitura e gravação em `localStorage`, validação e conciliação de dados locais/legados, importação, backup JSON e exportação de HTML portátil. O leitor PDF tem componentes incorporados e arquivos distribuídos; preservar também sua licença. Não foi identificado processo de build nem pasta `src` nesta cópia.

O acesso atual é local ao navegador. As áreas visuais não criam autenticação individual; a simples presença de dados de escolas diferentes não constitui isolamento seguro entre usuários. Não há backend ou banco central demonstrado nesta inspeção.

## 2. Organização pretendida

| Camada | Situação / direção |
| --- | --- |
| Interface | Hoje integrada ao HTML. Proposta: separar navegação, apresentação e fluxos sem alterar regras acadêmicas. |
| Domínio e casos de uso | Hoje integrados ao script. Proposta: separar validações, cálculos e operações por responsabilidade. |
| Persistência atual | `localStorage` e formatos de exportação. Preservar chaves e compatibilidade até substituição planejada. |
| Backend e banco | Não existem como componentes demonstrados. Multiusuário/multiescola exige projetar identidade, autorização, escopo e persistência compartilhada antes de implementação. |

⚠️ DECISÃO A1: definir stack, banco e hospedagem, incluindo SQL ou outra alternativa, depois de requisitos e custos conhecidos. ⚠️ DECISÃO A2: definir estrutura de `src`, build ou ausência dele e geração do HTML portátil.

### Modularidade e consultas por setor

Diretriz aprovada para a evolução do produto. Organizar as funcionalidades em módulos com responsabilidades próprias. Um setor pode usar vários módulos e um módulo pode atender vários setores. A escola configura os setores e as permissões sem exigir uma cópia da funcionalidade por setor. A divisão é lógica e deixa em aberto a tecnologia e a forma de implantação.

- **Responsabilidade sobre os dados.** O módulo de demandas mantém a identificação, a situação, a atribuição e o histórico dos repasses. O módulo de origem mantém o conteúdo especializado. Um encaminhamento referencia o registro de origem e expõe apenas o necessário à tarefa. Os setores usam as operações do módulo responsável para alterar a demanda, preservando uma única sequência de eventos.
- **Fila do setor.** Aplicar o escopo autorizado de instituição, unidade, setor e função antes de retornar dados. Filtrar e paginar a consulta na origem quando a persistência permitir. Trazer apenas os campos exibidos na lista. Carregar detalhes, anexos e histórico sob demanda, com autorização própria. Evitar consultas adicionais por linha e a carga integral de outras áreas.
- **Visão consolidada.** Painéis consultam totais e resumos autorizados. Abrir um indicador detalha somente o recorte escolhido. Após uma alteração, atualizar as filas e contagens afetadas. Se um indicador opcional estiver indisponível, sinalizar essa condição sem exibir zero ou bloquear uma fila independente. Se a autorização não puder ser verificada, preservar o sigilo.
- **Exemplo.** Para agendar uma conversa solicitada pela psicopedagogia, a secretaria recebe a identificação necessária, a ação, a situação e o prazo. A fila abre sem consultar pareceres, laudos ou notas. Ao confirmar o agendamento, a secretaria atualiza a demanda e a equipe solicitante acompanha o resultado pelo mesmo identificador.

**Revisão por fatia.** Descrever as dependências, os campos retornados e os limites da listagem. Com dados fictícios e verificação autorizada, comparar a abertura da mesma página antes e depois de ampliar o histórico de outro setor. Registrar tempo, volume lido e quantidade de consultas. Verificar se a página evita ler o histórico alheio e se aumentar o número de linhas não cria uma consulta extra por item. Definir metas de tempo e volume com base nas medições da fatia.

Na aplicação local atual, recortar a tela após ler um conjunto inteiro não reduz o volume lido. Documentar essa limitação quando ocorrer e preservar os formatos de armazenamento e backup até existir plano de migração compatível.

## 3. Dados e compatibilidade

A chave principal observada é `castilho-turmas-v1`; a inicialização também considera formatos e chaves anteriores. O backup JSON completo é validado antes de confirmação da restauração. A exportação HTML embute uma cópia do estado. Não mudar chaves, formatos, conciliação ou inicialização sem plano de migração, preservação de cópias anteriores e recuperação verificável.

Cada origem do navegador possui armazenamento separado. Dados de produção e backups protegidos não são insumos de testes. ⚠️ DECISÃO A3: definir fonte de verdade futura, estratégia de migração, conflitos, retenção e recuperação com dados fictícios.

## 4. Acesso, erros e datas

- **Acesso:** a seleção Coordenação/Professor organiza a interface e não autentica nem autoriza. ⚠️ DECISÃO A4: definir identidade, papéis, escopo por escola, autorização no servidor e revogação antes de compartilhar dados.
- **Erros:** o código contém avisos e validações locais; não foi estabelecido um contrato uniforme nesta auditoria. ⚠️ DECISÃO A5: definir categorias, mensagens, logs sem dados pessoais e tratamento de falhas de gravação/importação.
- **Datas:** o modelo histórico propõe distinguir data letiva local de instante de auditoria. ⚠️ DECISÃO A6: validar a convenção e seus formatos em cada operação antes de migrar dados.

**Integração futura e opcional com equipamentos.** O [controle de acesso físico por credencial](decisoes-pedagogicas.md#controle-de-acesso-físico-por-credencial) terá um módulo independente para integração com diferentes fabricantes. A credencial física poderá existir sem conta de usuário. Preservar a separação entre acesso a ambientes, circulação na escola, frequência por aula e jornada dos funcionários.

## 5. Decisões em aberto

| ID | Questão e opções | Impacto se adiada |
| --- | --- | --- |
| A1 | Stack, banco e hospedagem; comparar alternativas. | Não definir contratos nem migrações físicas. |
| A2 | Organização de `src`, build e empacotamento portátil; comparar extração gradual e alternativas. | Não mover código com segurança. |
| A3 | Fonte de verdade, migração, conflito e recuperação. | Não iniciar transição de dados. |
| A4 | Identidade e autorização por pessoa e escola. | Não disponibilizar operação compartilhada como segura. |
| A5 | Padrão de erros e observabilidade. | Specs de operação ficam sem contrato comum. |
| A6 | Convenção de datas, instantes e fusos. | Migrações podem alterar a interpretação de registros. |

## 6. Fatias de evolução propostas

**Referência histórica.** O parágrafo abaixo descreve a estratégia anterior de evolução do aplicativo. Para o novo produto, seguir as [etapas de revisão](planos/plano-inicial.md#etapas). A escolha da stack e a justificativa arquitetural dependem das jornadas revisadas.

Mapear contratos atuais; definir verificações de preservação; aprovar primeira SPEC; extrair uma responsabilidade pequena por vez; projetar e implementar infraestrutura compartilhada somente após decisões de segurança e dados. Sem framework, backend, banco ou migração nesta fase documental. Testes e instalação de dependências dependem de pedido explícito.

## 7. Necessidades arquiteturais complementares — propostas

- **Escopo institucional:** avaliar uma estrutura que represente organizações e suas instituições/unidades sem confundir seus significados. Toda operação, consulta, relatório e exportação deve respeitar as unidades autorizadas. Acesso a múltiplas unidades deve ser atribuído explicitamente; hierarquia não implica acesso automático.
- **Identidade e autorização:** diferenciar pessoa, conta, vínculo institucional, papel, ação e escopo. A futura gestão de permissões pela instituição exige definir quem pode delegar, limites dessa delegação, revogação e registro de alterações. Autorização deve ser verificada na camada confiável para cada operação, não apenas por menus.
- **Configuração e histórico:** projetar regras por contexto e período com preservação dos resultados existentes. Formas de versionamento, vigência, conflitos e recálculo exigem decisão antes da implementação. Não supor que configurações de uma escola são válidas para outra.
- **Interfaces por jornada:** prever acesso web administrativo confortável em computadores e notebooks e consultas do aluno utilizáveis em smartphones e tablets. Papéis podem compartilhar regras e dados autorizados sem compartilhar todas as telas.
- **Continuidade:** inventariar dados atuais e formatos, definir fonte de verdade e correspondências, validar migração com dados fictícios e prever recuperação antes de sincronizar ou mudar escrita. O sistema atual não sincroniza automaticamente.

⚠️ DECISÃO A7: definir modelo de organização, unidade e atribuição entre unidades, bem como escopo e limites da delegação. ⚠️ DECISÃO A8: definir modelo e governança de regras acadêmicas configuráveis, incluindo vigência e efeitos históricos.

| Decisão adicional | Opções e impacto se adiada |
| --- | --- |
| A7 | Avaliar hierarquias e concessões explícitas entre unidades; sem isso não fechar o modelo de autorização compartilhada. |
| A8 | Avaliar escopo, vigência, aprovação e histórico das regras; sem isso não generalizar períodos ou recálculos. |
