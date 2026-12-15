# Compatibilidade — Tópico 03 (anote a versão: copilot --version, claude --version, codex --version)

| Recurso testado                         | 🟣 Copilot | 🟠 Claude | 🟢 Codex | Observações |
|-----------------------------------------|-----------|-----------|----------|-------------|
| Skill nova-migracao-sql listada         |           |           |          |             |
| Skill ativada sozinha pela description  |           |           |          |             |
| Skill chamada por /nova-migracao-sql    |           |           |          |             |
| Skill executou o script Python          |           |           |          |             |
| Agente revisor (.claude/agents) listado |           |           |   n/a    |             |
| Campo tools respeitado (não editou)     |           |           |   n/a    |             |
| Hook PostToolUse disparou (hooks.log)   |           |           |          |             |
| Perfil -p barato                        |   n/a     |   n/a     |          |             |