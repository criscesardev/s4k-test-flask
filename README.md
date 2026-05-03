# s4k-test-flask

App Flask de prueba branded con S4K Stream — usada para validar el flujo de
deploy de **Python Apps** dentro de S4K Tools (CyberPanel plugin).

## Local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
gunicorn app:app -b 0.0.0.0:3000
# Open http://localhost:3000
```

## Deploy via S4K Tools

1. Panel CP → Sidebar → S4K Tools → Python Apps → Crear app
2. Source: Git repo → `https://github.com/criscesardev/s4k-test-flask.git`
3. Branch: `main`
4. Python version: 3.12
5. Requirements file: `requirements.txt`
6. Start command: `gunicorn app:app -b 0.0.0.0:$PORT`
