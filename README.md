# Laboratorio 2 — Ciclo de Vida DevOps, GitHub Flow y PRs

Repositorio plantilla para el curso de Maestría en DevOps, CI/CD y Flujos de Trabajo de Software.

## 1. Ejecución local

### Opción A: Python (FastAPI)
```bash
cd python-fastapi
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- **API:** `http://localhost:8000/health`
- **Pruebas:** `pytest`

### Opción B: Java (Spring Boot)
```bash
cd java-springboot
mvn spring-boot:run
```
- **API:** `http://localhost:8080/health`
- **Pruebas:** `mvn test`

## 2. Reto del Laboratorio (GitHub Flow)
1. Crea una rama corta a partir de `main` (ej. `git checkout -b feat/restar-endpoint`).
2. Agrega un nuevo endpoint (`/restar/{a}/{b}`) y su prueba unitaria correspondiente.
3. Usa un asistente de IA gratuito (GitHub Copilot Free, Continue + Ollama o Gemini) para:
   - Revisar tu `git diff` en busca de posibles mejoras o errores.
   - Redactar tu mensaje de commit siguiendo **Conventional Commits** (ej. `feat(api): add subtract endpoint`).
4. Haz `push` de tu rama y abre un **Pull Request** hacia `main`.
5. Pide a otro miembro del equipo (rol Dev, QA o Manager) que revise el PR antes de hacer *merge*.
