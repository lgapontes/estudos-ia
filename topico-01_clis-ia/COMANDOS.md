# Comandos executados em cada CLI

## Setar ambiente
```
call scripts\ambiente.bat
```

## Se quiser gravar o PATH nas variáveis do usuário pelo PowerShell

Não utilizar esse comando. Deixei aqui apenas como referência.

### Adicionar variável no PATH
```
powershell -Command "[Environment]::SetEnvironmentVariable('Path', [Environment]::GetEnvironmentVariable('Path','User') + ';C:\dev\node\global', 'User')"
```

### Remover variável do PATH
```
powershell -Command "$p=[Environment]::GetEnvironmentVariable('Path','User') -split ';' | Where-Object { $_ -and $_.TrimEnd('\') -ne 'C:\dev\node\global' }; [Environment]::SetEnvironmentVariable('Path', ($p -join ';'), 'User')"
```

### Conferir se a variável existe no PATH
```
powershell -Command "[Environment]::GetEnvironmentVariable('Path','User') -split ';'"
```

## Ajustar global do Node
```
call scripts\ambiente.bat
node -v
npm uninstall -g @anthropic-ai/claude-code
npm config delete prefix
npm config get prefix
rmdir /s /q C:\dev\node\global
npm install -g @anthropic-ai/claude-code
claude --version
```

## Global do Node na pasta do próprio Node

Os CLIs (`claude.cmd` etc.) ficam em `C:\dev\node\node-v22.17.1-win-x64`, que já está no PATH
(via `scripts\ambiente.bat` ou PATH do usuário). Não é preciso PATH extra e cada versão do Node
tem seu próprio global.

### Migrar de C:\dev\node\global (uma vez)
```
call scripts\ambiente.bat
node -v
npm uninstall -g @anthropic-ai/claude-code
npm config delete prefix
npm config get prefix
rmdir /s /q C:\dev\node\global
npm install -g @anthropic-ai/claude-code
claude --version
```
Depois remova `C:\dev\node\global` do PATH do usuário, se você o adicionou
(Iniciar → "Editar as variáveis de ambiente da sua conta" → Path).

## GitHub Copilot CLI 
```
npm install -g @github/copilot
copilot --version
copilot
```

## Claude Code
```
npm install -g @anthropic-ai/claude-code
claude --version
claude
```

## OpenAI Codex CLI
```
npm install -g @openai/codex
codex --version
codex
```