# Arquitetura: estado e direção

## Observado no código

- `dist/index.html` reúne marcação, estilos, JavaScript, dados iniciais e componentes incorporados para PDF. Não foi identificada pasta `src` ou processo de build nesta cópia.
- A navegação usa `data-view`, seções e funções de renderização; áreas de Coordenação e Professor compartilham o estado da aplicação. Há telas com conteúdo criado dinamicamente.
- `persist` grava a coleção em `localStorage` sob `castilho-turmas-v1`. A inicialização valida e combina dados locais e incorporados e lê chaves anteriores em cenários legados.
- `backup`, `offline` e `restoreFile` tratam, respectivamente, backup JSON, HTML portátil e restauração. Esta última valida o conteúdo e pede confirmação antes de substituir dados.
- `dist/pdf.mjs`, `dist/pdf.worker.mjs` e a licença existem na distribuição. A página também contém componentes PDF incorporados; o papel de cada arquivo deve ser examinado antes de qualquer extração.

Referência: `dist/index.html`, seções e controles nas linhas 76–94; chaves e inicialização por volta das linhas 293 e 362–363; persistência na 381; backup e restauração nas 539–543. As linhas podem mudar.

## Direção proposta

Separar gradualmente apresentação, navegação, regras, persistência e importação/exportação, com contratos explícitos. A futura `src/` será organizada após decidir como produzir `dist/` e o HTML portátil. Não presumir que mover scripts ou estilos preserve o funcionamento offline.

Antes de cada extração: mapear dependências e efeitos, definir critério de equivalência, preservar ordem de inicialização e interfaces, e verificar persistência, dados legados, impressão, restauração e portabilidade com dados fictícios. Testes e instalações dependem de solicitação explícita.

Decisões pendentes: estrutura da `src`, ferramenta ou ausência de build, produção do HTML portátil, estratégia de testes e política para dados incorporados. Consulte também [arquitetura histórica](../projeto/05-arquitetura-migracao-e-operacao.md).
