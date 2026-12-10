# Abrir o Castilho Gestão Escolar no VS Code

Esta cópia contém o código-fonte publicado no Site. Ela não contém seu backup JSON nem as informações salvas no navegador.

## 1. Extrair e abrir

1. Extraia `Castilho_Gestao_Escolar_VSCode.zip` para uma pasta sua, por exemplo `C:\Projetos\CastilhoGestaoEscolar`.
2. No VS Code, escolha **File > Open Folder...** e selecione a pasta extraída.
3. No Explorer do VS Code, confirme que existem `README.md` e a pasta `dist`; o aplicativo está em `dist/index.html`.

## 2. Executar localmente

O projeto é estático e não precisa instalar pacotes Node. Abra **Terminal > New Terminal** no VS Code e execute no Windows:

```powershell
py -m http.server 8000 --directory dist
```

Se `py` não existir, tente:

```powershell
python -m http.server 8000 --directory dist
```

Mantenha o terminal aberto e acesse `http://localhost:8000` no navegador. Para parar o servidor, volte ao terminal e pressione `Ctrl+C`.

## 3. Dados

O navegador trata `localhost` como uma origem diferente do Site publicado. Por isso, as alterações feitas localmente não atualizam o Site e os dados não aparecem automaticamente entre os dois endereços. Mantenha seu backup completo JSON seguro. Depois de abrir a cópia local, use a opção de restauração de backup completo do próprio aplicativo para carregar os dados nela. Confira a turma e as notas antes de editar.

## 4. Publicação

Esta cópia ZIP não tem histórico Git nem credenciais de publicação. Use-a para executar e estudar o código no VS Code. Para publicar alterações, atualize o repositório conectado ao Site por um fluxo Git autorizado e gere uma nova publicação pelo Sites. Nunca coloque tokens, senhas ou backup de dados dentro do repositório.
