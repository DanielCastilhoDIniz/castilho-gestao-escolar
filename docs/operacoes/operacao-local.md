# Operação local e proteção de dados

O aplicativo estático é servido a partir de `dist/`; o ambiente em uso foi aberto com Live Server. O navegador mantém armazenamento por origem: endereço e porta diferentes podem mostrar dados diferentes. Mudanças locais não sincronizam automaticamente com o site anterior.

O código usa armazenamento local, backup JSON e HTML portátil; a restauração completa valida o conteúdo e solicita confirmação. Gerar uma cópia não prova que o arquivo foi guardado. Antes de uma mudança que possa afetar dados, o proprietário deve ter uma cópia completa restaurável em local seguro. Não abrir ou manipular os arquivos protegidos por `AGENTS.md` durante a documentação.

Não publicar ou adicionar dados escolares, credenciais ou tokens ao repositório. O `.gitignore` ajuda a excluir arquivos correspondentes, mas não protege arquivos já rastreados nem substitui uma revisão antes de qualquer publicação. Não limpar armazenamento nem alterar chaves ou formatos sem plano compatível.

Testes e instalação de dependências somente quando o proprietário pedir. Procedimentos de recuperação, verificação com dados fictícios e versões compatíveis ainda precisam ser detalhados; não executar restauração sobre dados de trabalho como simples conferência.
