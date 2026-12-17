# Orientações para o Castilho Gestão Escolar

- Para localizar a etapa de uma fatia, revisar a sequência SDD ou retomar o desenvolvimento de onde parou, consulte [a skill de acompanhamento do fluxo](skills/sdd-fluxo/SKILL.md).

- Antes de qualquer mudança, execute `git status --short --branch`; relate e preserve alterações locais, sem descartá-las ou sobrescrevê-las.
- A branch de trabalho esperada é `refatoracao/estrutura-inicial`, no remoto `origin`; confira o estado real.
- Não abra, copie, imprima, altere ou adicione ao Git o backup JSON de dados escolares nem os JSON de boletins em `tests/fixtures`. Não exponha dados pessoais, notas, credenciais ou tokens.
- Preserve dados no navegador e compatibilidade com backups JSON. Não limpe armazenamento nem altere chaves ou formatos sem plano de migração compatível. Origens distintas têm armazenamento separado.
- Não publique, faça deploy, push, commit, reset, force-push ou descarte alterações sem solicitação explícita.
- Não execute testes nem instale dependências sem solicitação explícita.
- O aplicativo estático usa Live Server e está concentrado em `dist/index.html`; confirme a estrutura antes de modificá-la. Preserve `dist/pdf.mjs`, `dist/pdf.worker.mjs` e a licença correspondente.
- Trate especificações e registros em `docs/` como referências históricas a confirmar no código. Prefira alterações incrementais; não reescreva a aplicação inteira nem introduza framework ou backend nesta etapa.
- Para mudanças de engenharia, siga os princípios e critérios de revisão em `docs/quality-gates.md`, respeitando a regra de não executar testes ou instalar dependências sem solicitação explícita.
