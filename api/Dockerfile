FROM python:3.12-alpine

WORKDIR /app

# Instala las dependencias de Python
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el codigo fuente de la API
COPY src/app.py .

EXPOSE 5000

CMD ["python", "app.py"]
