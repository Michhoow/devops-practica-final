# Imagen base liviana de Python
FROM python:3.12-slim

WORKDIR /app

# Dependencias primero para aprovechar la caché de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código de la app
COPY app.py .

# Render indica el puerto con la variable PORT; en local se usa 5000
ENV PORT=5000
EXPOSE 5000

# Servidor de producción
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT} app:app"]
