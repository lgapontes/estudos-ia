---
name: nova-migracao-sql
description: Cria um novo arquivo de migração SQL versionado (MySQL/PostgreSQL) com cabeçalho e rollback. Use quando o usuário pedir para criar/alterar tabelas ou colunas.
---
# Nova migração SQL

1. Rode `python .agents/skills/nova-migracao-sql/scripts/proximo_numero.py` (a partir da raiz do projeto) para descobrir o próximo número (VNNN).
2. Copie `.agents/skills/nova-migracao-sql/modelos/migracao.sql` para `backend/database/migrations/VNNN__descricao.sql`.
3. Preencha o SQL com comandos idempotentes (`CREATE TABLE IF NOT EXISTS`).
4. Crie também `VNNN__descricao.rollback.sql`.
5. **Nunca** use `DROP` sem confirmar com o usuário.
6. Rode `scripts\db-migrate.bat` em banco de teste e mostre o resultado.