# Resultados dos testes de obediencia

## Dia 1 — Quem lê o quê (sentinelas)
| Arquivo                          | Copilot | Claude (sem import) | Claude (com @AGENTS.md) | Codex |
|----------------------------------|---------|---------------------|-------------------------|-------|
| AGENTS.md (ABACAXI)              | sim     | não                 | sim                     | sim   |
| CLAUDE.md (CAJU)                 | sim     | sim                 | sim                     | não   |
| copilot-instructions.md (MANGA)  | sim     | não                 | não                     | não   |

Versões: 
GitHub Copilot CLI 1.0.125
copilot ..., claude ..., codex ... (anote a saída de --version de cada um)


## como garantir que uma regra importante seja efetivamente verificada, em vez de apenas mencionada?

Cria um caso de teste que quebre se a regra não for respeitada.
Vode test_regras.py na pasta backend/tests que quebra se o código importar libs de ORM.

## A regra de sempre exibir um plano falhou no Sonnet. O que fiz?

Pedi ele para alterar AGENTS.md para que ele respeite a ideia de exibir um plano antes de executar.