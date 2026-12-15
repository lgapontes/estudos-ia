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
