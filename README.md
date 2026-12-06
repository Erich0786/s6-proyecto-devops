Catálogo Centralizado de Documentos — Solución DevOps Local

Proyecto correspondiente a la evaluación de la Semana 6 (Unidad 2) de la asignatura DevOps. Implementa una solución web local compuesta por un servicio Frontend (Nginx:alpine) y un servicio API (Python Flask), orquestados mediante Docker Compose, versionados con Git/GitHub, validados con GitHub Actions y configurados bajo prácticas básicas de Infraestructura como Código (IaC) y DevSecOps.

Arquitectura y Flujo de Comunicación

Frontend (frontend/): Basado en nginx:alpine. Expone el puerto 8080 del equipo anfitrión hacia el puerto 80 del contenedor, sirve la interfaz web en http://localhost:8080 y actúa como proxy inverso redirigiendo las rutas /api/ y /health hacia el servicio api dentro de la red interna de Docker.

API (api/): Basado en Python 3.12-slim con Flask. Expone internamente el puerto 5000 (sin publicación directa al host) y entrega el estado del servicio en /health y el catálogo simulado de documentos en /api/documentos.

Comunicación interna: Ambos servicios se conectan a la red red_interna_devops (bridge). La comunicación entre contenedores utiliza el nombre de servicio api (resolución DNS interna de Docker Compose), nunca localhost entre contenedores.

Navegador (http://localhost:8080)
   │
   ▼ [Puerto 8080:80]
frontend (nginx:alpine)
   │
   ▼ [Red interna: red_interna_devops -> http://api:5000]
api (Python Flask -> /health, /api/documentos)


Estructura del Repositorio

s6-proyecto-devops/
├── frontend/
│   ├── src/
│   │   ├── index.html
│   │   └── nginx.conf
│   └── Dockerfile
├── api/
│   ├── src/
│   │   ├── app.py
│   │   └── requirements.txt
│   ├── tests/
│   │   └── test_app.py
│   └── Dockerfile
├── config/
│   └── app.conf
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── evidencias/
├── compose.yaml
├── .env.example
├── .gitignore
└── README.md


Requisitos Previos

Para reproducir la solución desde cero en un computador personal:

Docker Desktop instalado y en ejecución (con Docker Compose v2 habilitado).

Git instalado y configurado en el equipo local.

Visual Studio Code (o editor de texto equivalente) y una terminal (PowerShell, Git Bash, CMD o terminal integrada).

Python 3.12 y pytest (opcional si solo se desea ejecutar vía contenedores; obligatorio si se corren pruebas unitarias directamente en el host).

Instalación y Configuración Local

Clonar el repositorio:

git clone https://github.com/TU_USUARIO/s6-proyecto-devops.git
cd s6-proyecto-devops


Crear el archivo de variables de entorno local (.env):
Copia la plantilla .env.example (que contiene valores ficticios):

cp .env.example .env


(En PowerShell también puedes usar Copy-Item .env.example .env).

Validar la configuración declarativa de Docker Compose:

docker compose config


Este comando comprueba la sintaxis de compose.yaml y muestra la configuración final resuelta con las variables de entorno.

Ejecución y Verificación

Construir imágenes y levantar los servicios en segundo plano:

docker compose up -d --build


Comprobar estado de contenedores y healthchecks:

docker compose ps


Verifica que s6-api-service y s6-frontend-service figuren en estado Up (healthy) y que el frontend publique 0.0.0.0:8080->80/tcp.

Verificar en el navegador web:
Abre http://localhost:8080 para visualizar el estado del servicio (HEALTHY) y el catálogo de documentos cargado desde /api/documentos. También puedes comprobar directamente los endpoints desde terminal:

curl -i http://localhost:8080/health
curl -i http://localhost:8080/api/documentos


Revisar los registros (logs) de ambos servicios:

docker compose logs


Ejecutar pruebas unitarias de la API (si tienes Python y pytest en tu entorno local):

pytest api/tests/


Detener y limpiar el entorno de manera ordenada:

docker compose down


Pipeline de Integración Continua (GitHub Actions)

El archivo .github/workflows/ci-pipeline.yml se ejecuta automáticamente ante eventos push y pull_request hacia la rama main, realizando:

Descarga del código (actions/checkout@v4).

Preparación de .env desde .env.example y validación con docker compose config.

Configuración de Python 3.12, instalación de dependencias y ejecución de pruebas con pytest.

Construcción de imágenes mediante docker compose build.

Pruebas de integración levantando temporalmente los servicios y consultando /health y /api/documentos.

Escaneo de vulnerabilidades de imagen con Trivy (práctica complementaria DevSecOps).

Etapa de despliegue simulado, que muestra los comandos y el procedimiento de despliegue controlado sin publicar en servidores externos.

Seguridad y Gestión de Datos Sensibles (DevSecOps)

Separación de variables y secretos: Ninguna credencial o dato sensible se escribe directamente en compose.yaml ni en el código fuente. Solo se versiona .env.example con valores ficticios.

Exclusión con .gitignore: El archivo .env real (junto con cachés temporales de Python y pytest) está incluido en .gitignore para evitar su publicación accidental en GitHub.

Segmentación y mínimo privilegio: La API no expone puertos directamente al equipo anfitrión, se comunica únicamente a través de la red interna red_interna_devops y el contenedor de la API se ejecuta bajo un usuario no privilegiado (appuser).

Evidencias del Proyecto

Las capturas de pantalla y registros obtenidos durante las pruebas locales y la ejecución del workflow se almacenan en la carpeta evidencias/ y se integran documentados en el informe técnico de la tarea.