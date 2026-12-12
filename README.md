# Práctica Final DevOps · CI/CD con GitHub Actions

App web "Hola Mundo" en Python (Flask), con pruebas unitarias (pytest), Docker y despliegue automático a producción.

**Autor:** J. Michael Martinez Almonte · 2024-2440 · ITLA

## Estructura
| Archivo | Para qué sirve |
|---|---|
| `app.py` | App web (Flask): `/`, `/api/saludo/<nombre>` y `/health` |
| `tests/test_app.py` | Pruebas unitarias con pytest |
| `Dockerfile` | Imagen de la app con gunicorn |
| `.github/workflows/ci-cd.yml` | Pipeline de CI/CD |

## Pipeline (en cada push a `main`)
1. **test**: instala las dependencias y ejecuta las pruebas unitarias.
2. **docker**: si las pruebas pasan, crea la imagen y la sube a Docker Hub (`latest` + SHA del commit).
3. **deploy**: publica esa imagen en producción en Render usando su API y espera a que quede `live`.

Si una prueba falla, el pipeline se detiene y no se sube ni se publica nada.

## Secrets del repositorio
| Secret | Valor |
|---|---|
| `DOCKERHUB_USERNAME` | Usuario de Docker Hub |
| `DOCKERHUB_TOKEN` | Access token de Docker Hub (Read & Write) |
| `RENDER_API_KEY` | API key de Render |
| `RENDER_SERVICE_ID` | ID del servicio en Render (`srv-...`) |

## Correr en local
```
pip install -r requirements-dev.txt
pytest -v
docker build -t michhoow/devops-practica-final .
docker run -p 5000:5000 michhoow/devops-practica-final
```
