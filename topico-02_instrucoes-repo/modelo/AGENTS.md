# AGENTS.md

## Visão do projeto
Sistema X: backend Flask (Python 3.11) + frontend React 19 + Material UI. Banco MySQL (SQL puro, sem ORM).

## Comandos
- Backend: `cd backend && .venv\Scripts\activate && flask --app app run --debug`
- Testes backend: `cd backend && pytest -q`
- Front: `cd frontend && npm run dev` · Testes: `npm test` · Lint: `npm run lint`
- Migrações: `scripts\db-migrate.bat`

## Arquitetura
- `backend/app.py` registra Blueprints em `backend/routes/`; regras em `backend/services/`; SQL em `backend/database/`.
- Autenticação JWT (PyJWT), decorator `@exige_jwt`.
- Banco: toda mudança = novo arquivo em `database/migrations/VNNN__descricao.sql` (nunca editar um já aplicado).

## Regras
- **NÃO** instale nada com NPM ou PIP, apenas aplique os pedidos.
- Mudanças pequenas e focadas.
- Responda em português do Brasil; código, nomes de funções e variáveis em português (padrão do projeto).
- Não adicionar dependências sem perguntar. Preferir Flask/SQL puro; **não usar Django, ORMs ou frameworks pesados**.
- Segredos só em `.env` (nunca commitar). Não ler/alterar `.env*` nem `*.pem`.
- Toda alteração de comportamento exige teste (pytest/vitest).
- Ao terminar: rodar testes e listar arquivos alterados.

## Fluxo obrigatório antes de alterar arquivos
- Se a tarefa criar ou alterar **2 ou mais arquivos**, PARE antes de qualquer edição e apresente o plano. Não use `create`/`edit` até receber aprovação explícita ("ok", "pode seguir").
- O plano deve conter: (1) lista COMPLETA de arquivos a criar/alterar, sem omitir nenhum (inclusive `__init__.py`, testes e config); (2) resumo da mudança em cada arquivo; (3) trechos principais de código quando houver lógica nova; (4) decisões ou dúvidas em aberto.
- Perguntas de esclarecimento (ex.: escolha de driver) NÃO valem como aprovação do plano. Primeiro resolva as dúvidas, depois apresente o plano final e espere o "ok".
- Se durante a execução surgir um arquivo fora do plano aprovado, pare e peça nova aprovação.
- Alterações em 1 único arquivo podem ser feitas direto, informando o que mudou.

## Definição de pronto
Testes passando, lint ok, README/docs atualizados, sem segredos no diff.