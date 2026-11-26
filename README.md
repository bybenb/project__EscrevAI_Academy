# EscrevAI Academic

Plataforma de correção textual e análise académica assistida por IA.

## Requisitos

- Python 3.11+
- Node.js 18+
- Conta Neon.tech (PostgreSQL)

## Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env              # preenche DATABASE_URL e SECRET_KEY
uvicorn app.main:app --reload
```



