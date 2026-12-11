# Guia de desenvolvimento

Este é o ponto de entrada para continuar o Castilho Gestão Escolar no VS Code. A cópia foi organizada a partir dos arquivos disponíveis em 10/12/2026; funcionalidades e dados devem ser conferidos antes de mudanças.

## Onde está cada coisa

| Local | Finalidade |
| --- | --- |
| `dist/index.html` | Aplicativo executado e código a alterar nesta cópia; HTML, estilos, lógica e dados incorporados estão concentrados nele. |
| `dist/pdf.mjs`, `dist/pdf.worker.mjs` | Arquivos do leitor de PDF; preserve a licença correspondente. |
| `docs/projeto/` | Sete documentos fonte de especificação, índice e versão consolidada gerada. |
| `docs/specs/` | Especificação inicial e cenários de aceitação. |
| `docs/entregas/` | Registros de incrementos, limites e evidências. |
| `tests/` | Testes automatizados do aplicativo e dados de teste. |
| `scripts/` | Ferramenta de consolidação da documentação. |
| `PLANO_DE_ACAO_INTERFACE.md` | Registro do plano de interface e sua execução. |

## Executar e preservar dados

Abra a pasta raiz no VS Code e sirva `dist` com Live Server ou com `py -m http.server 8000 --directory dist`. O endereço em uso é `http://127.0.0.1:5500/dist/`. Cada origem do navegador mantém seu próprio armazenamento; mudar porta ou endereço pode apresentar dados diferentes. O backup completo JSON pode ser restaurado pelo aplicativo. Antes de alterações ou testes que manipulem dados, exporte uma cópia completa e guarde-a em local seguro. Não publique backups, dados pessoais ou credenciais. O padrão `Backup_*.json` já consta em `.gitignore`; isso não remove arquivos já rastreados.

## Como trabalhar

1. Descreva a mudança e consulte os requisitos em [projeto](projeto/README.md), além da entrega e dos testes relacionados.
2. Confirme o comportamento no código e na interface: especificação é intenção, e registro de entrega é evidência histórica, não garantia de funcionamento atual.
3. Faça mudanças pequenas em `dist/index.html`, mantendo compatibilidade de dados e backups. Evite reestruturar o arquivo inteiro junto de uma alteração funcional.
4. Execute os testes pertinentes com Node.js, por exemplo `node tests/classes.cjs`. Confira também a interface no navegador. `tests/pdf-fixtures.cjs` tem pré-requisitos adicionais descritos no README principal.
5. Atualize requisitos, decisões, critérios de aceitação e registro da entrega quando necessário. Para alterar a especificação, edite os sete arquivos numerados em `docs/projeto/` e execute `python scripts/build-project-docs.py`; não edite o consolidado diretamente.

O Node.js não foi encontrado no ambiente durante a organização inicial, portanto os testes não foram executados nessa ocasião. O registro de E3 também informa que sua suíte não foi executada. A ausência do Node não impede abrir o aplicativo estático.

## Pontos a revisar

- O README principal reúne descrições históricas: menciona o 2º ano como futuro e, mais adiante, sua inclusão; também descreve cadastros e diário como planejados, enquanto as entregas E2 e E3 relatam implementação. Verifique cada caso no aplicativo e nos testes antes de atualizar o estado oficial.
- O índice de especificações registra E1, E2 e E3, mas os documentos de planejamento podem conter etapas e afirmações anteriores às entregas. Revisá-los progressivamente, preservando o histórico de decisões.
- A cópia não forneceu histórico Git utilizável na inspeção inicial. Antes de depender de versionamento, confirme a configuração local e crie um marco inicial somente após revisar o conteúdo e exclusões.
- O backup restaurado no navegador é separado do código e do site anterior. Não é possível concluir igualdade integral entre eles apenas pela presença do arquivo.
