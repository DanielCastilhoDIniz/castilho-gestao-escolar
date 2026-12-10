# E1 — Áreas e navegação do proprietário

Estado: B01 e B02 implementadas nesta entrega. Cadastros, vínculos docentes, diário e autenticação por profissional continuam nas próximas etapas.

## Comportamento entregue

- Abertura em uma tela com Coordenação e Professor. Escolher uma área não modifica o boletim nem concede permissões.
- Coordenação mantém panorama, turmas, notas, pendências, alunos, relatórios, gestão e regras.
- Professor possui início focado em notas, acompanhamento, análises e relatórios, com turma/disciplina selecionáveis pelo proprietário.
- A área Professor não inventa vínculos: o início informa que ainda não há cadastro/atribuição docente; o contexto selecionado não equivale a turma atribuída.
- Trocar área preserva a última tela de cada área durante a sessão e mantém os filtros da seleção quando a outra navegação não os modifica. As duas áreas compartilham a base e os controles existentes, não cópias independentes.
- Rotas de coordenação abertas a partir de um atalho do proprietário mudam a identificação para Coordenação. Isso organiza a interface e não constitui autorização no servidor.
- Menu com ícones e nomes, recolhível no computador; controles de abrir/fechar em tela pequena, com estado expandido, fechamento por Escape e isolamento de foco por inert durante a navegação móvel.
- Cabeçalho compacto com título, instituição, identificação de área e troca; rodapé de uma linha. Fonte/contexto e informações de cópias em Sobre e origem dos dados.
- Relatórios identificam área de trabalho e modo de acesso; impressão continua usando a base e os filtros acadêmicos.
- HTML editável reabre na escolha de área e conserva o snapshot. HTML somente consulta mantém bloqueios e permite navegar pelas áreas sem editar registros.

## Verificação realizada

Teste novo: `tests/work-areas.cjs`. Cobre entrada, seleção inválida, alternância, última tela, preservação do JSON acadêmico e da impressão digital dos dados, busca, indicação de vínculos ausentes, rotas completas da coordenação, navegação desktop/móvel por estado, guarda de rascunho inválido, informações de origem e reinício portátil.

Testes existentes executados: recuperação; coordenação; consulta portátil; layout; fechamento; identidade/logo; avaliações; filtros de pendências; disciplinas/migração. Sem alteração do seed dos boletins ou da configuração de hospedagem.

Conferência visual em navegador desktop: escolha das áreas, início Professor, seleção de Física I, abertura de notas, troca para Coordenação e retorno mantendo busca, recolhimento de menu, informações de origem e retorno ao trabalho. Estados de navegação móvel são cobertos por teste com media query simulada; não houve conferência visual em aparelho móvel.

## Limites e próximo percurso

Sem novas contas, restrições por profissional, banco central ou sincronização. Proprietário continua com acesso completo. Não há botões de cadastro/diário que finjam implementar essas etapas. O próximo percurso é B03/B04: estrutura de ano/turma e oferta da disciplina, seguida de professores/vínculos e alunos/matrículas.
