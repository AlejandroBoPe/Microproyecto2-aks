# Dockerfile para la aplicación stub de clasificación de imágenes
FROM python:3.9-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivos de la aplicación
COPY app_stub.py .

# Instalar dependencias mínimas
RUN pip install flask

# Exponer puerto
EXPOSE 5000

# Variables de entorno
ENV PORT=5000
ENV FLASK_APP=app_stub.py

# Comando para ejecutar la aplicación
CMD ["python", "app_stub.py"]
