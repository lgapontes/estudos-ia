# Conceitos de configuração

Conceitos de Agente, subagente, skill, comando, hook e perfil.

## Agente

- Onde fica o arquivo?
- Quem o aciona (eu, o modelo ou um evento)?
- O que ele NÃO faz?

## Exemplo de tarefa em um sistema configurado

Tarefa: "adicionar a coluna cpf à tabela usuarios".

- O AGENTS.md já diz, sempre, que mudanças de banco viram um arquivo novo em backend\database\migrations\ e que não se usa ORM.
- Você inicia o CLI com um perfil equilibrado (no Codex, codex sem -p; nos outros, escolhendo o modelo com /model).
- Pede ao agente planejador, que roda como subagente e devolve um plano sem editar nada.
- Na implementação, o modelo percebe que o pedido combina com a description da skill nova-migracao-sql e segue o procedimento dela (ou você força com /nova-migracao-sql, usando-a como comando).
- Cada arquivo editado dispara o hook que roda scripts\formatar.py.
- Por fim, o agente revisor analisa o diff.

## IDs dos modelos:
claude-sonnet-5.5
petrobras/HubModelos/deepseek-v4-pro
Claude Opus 5.5

## Configuração dos TOOLS dos agentes

Quando o GitHub Copilot carrega agentes definidos no formato do Claude (`.claude/agents/*.md`), ele mapeia automaticamente tanto os **aliases padrão do Copilot** quanto os **nomes de ferramentas nativos do Claude Code** na diretiva `tools` do frontmatter YAML. Todos os nomes são *case-insensitive* (não diferenciam maiúsculas de minúsculas).

### Aliases Padrão e Nomes Aceitos (Mapeamento Direto)

| **Alias Padrão (Copilot)** | **Nomes Alternativos / Claude Code Aceitos** | **O que permite fazer** |
|---|---|---|
| **`read`** | `Read`, `NotebookRead`, `view`, `getFile` | Ler conteúdo de arquivos e notebooks. |
| **`edit`** | `Edit`, `MultiEdit`, `Write`, `NotebookEdit`, `createFile`, `editFiles`, `deleteFiles` | Criar, editar, refatorar ou excluir arquivos. |
| **`search`** | `Grep`, `Glob`, `codeSearch` | Buscar arquivos (por nome/padrão) ou texto/regex no código. |
| **`execute`** | `shell`, `Bash`, `powershell`, `runCommand` | Executar comandos no terminal/shell. |
| **`web`** | `WebSearch`, `WebFetch` | Pesquisar na web e buscar conteúdo de URLs. |
| **`agent`** | `custom-agent`, `Task` | Invocar ou delegar tarefas a outros subagentes. |
| **`todo`** | `TodoWrite` | Criar e gerenciar listas de tarefas (exclusivo do VS Code). |
| **`pr`** | — | Criar, gerenciar ou atualizar Pull Requests (GitHub). |
| **`issue`** | — | Criar, gerenciar ou atualizar Issues (GitHub). |

Exemplo de uso:
```
---
name: revisor-codigo
description: Analisa código e roda testes sem alterar arquivos de produção.
tools: ["read", "search", "execute"]
---
```