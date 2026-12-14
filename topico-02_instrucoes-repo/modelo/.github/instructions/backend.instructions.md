---
applyTo: "**/backend/**/*.py"
---
# Regras do backend (Python/Flask)
- Toda rota nova devolve JSON no envelope {"dados": ..., "erro": ...}, igual a backend/routes/saude.py.
- Rotas que alteram dados usam o decorator @exige_jwt de backend/auth.py.
- Funções com type hints e docstring curta em português.
- Para log, use logging.getLogger(__name__); nunca print.