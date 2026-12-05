# Proyecto DevOps - Catalogo de Documentos Internos (Unidad 2)

Solucion web local reproducible compuesta por una interfaz web (`frontend` en Nginx) y una API REST (`api` en Python Flask), integrada mediante Docker Compose y automatizada con GitHub Actions.

## Estructura del Proyecto

```text
s6-proyecto-devops/
├── frontend/
│   ├── src/
│   │   └── index.html
│   └── Dockerfile
├── api/
│   ├── src/
│   │   ├── app.py
│   │   └── requirements.txt
│   ├── tests/
│   │   └── test_app.py
│   └── Dockerfile
├── config/
│   └── nginx.conf
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── docker-compose.yml
├── .env.example
├── .gitignore
├── README.md
└── evidencias/
```

## Requisitos Previos

- Docker Desktop instalado y en ejecucion (con Docker Compose habilitado).
- Git instalado.
- Navegador web.

## Instrucciones de Ejecucion Local

1. **Preparar las variables de entorno:**
   Copia el archivo `.env.example` a `.env` en la raiz del proyecto:
   ```bash
   cp .env.example .env
   ```

2. **Validar la configuracion declarativa:**
   ```bash
   docker compose config
   ```

3. **Construir e iniciar los servicios en segundo plano:**
   ```bash
   docker compose up -d --build
   ```

4. **Verificar el estado y los healthchecks:**
   ```bash
   docker compose ps
   ```
   Ambos contenedores (`catalogo-api` y `catalogo-frontend`) deben mostrar el estado `Up (healthy)`.

5. **Acceder a la aplicacion en el navegador:**
   Abre `http://localhost:8080` para visualizar el catalogo, filtrar por categoria y comprobar el estado de la API.

6. **Revisar los registros (logs):**
   ```bash
   docker compose logs
   ```

7. **Detener y limpiar el entorno:**
   ```bash
   docker compose down
   ```

## Ejecucion de Pruebas Unitarias Locales

Dentro de la carpeta `api/`:
```bash
pip install -r src/requirements.txt
pytest tests/test_app.py -v
```
