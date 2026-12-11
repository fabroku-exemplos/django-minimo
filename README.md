# Django mínimo

O menor projeto Django que sobe no [Fabroku](https://docs.fabroku.fabricadesoftware.ifc.edu.br) sem nenhuma variável obrigatória.

| Arquivo | Para quê |
|---|---|
| `requirements.txt` | Dependências; o Fabroku detecta Python por ele |
| `.python-version` | Versão do Python |
| `Procfile` | `web` sobe o gunicorn; `release` roda as migrations a cada deploy |

## No Fabroku

1. **Novo app** → este repositório, branch `main` → **Deploy App**.
2. Opcional: **Criar serviço → PostgreSQL**. O `DATABASE_URL` aparece sozinho e o app passa a usar o Postgres.
3. Recomendado: defina `SECRET_KEY` nas variáveis do app (sem ela, o login do admin cai a cada restart).

## Local

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate && python manage.py runserver
```
