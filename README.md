# Flask Students API - Tarea 1 Sistemas Distribuidos

Esta aplicación Flask proporciona una API REST para gestionar información de estudiantes utilizando Docker y JSON para persistencia de datos.

## Estructura del proyecto

```
.
├── app.py                 # Aplicación Flask principal
├── students.json          # Base de datos JSON con 50 estudiantes
├── generate_students.py   # Script para generar datos de estudiantes
├── Dockerfile            # Configuración Docker
├── docker-compose.yml    # Configuración Docker Compose
├── requirements.txt      # Dependencias Python
└── README.md            # Este archivo
```

## Endpoints disponibles

- `GET /` - Página de inicio con información de la API
- `GET /students/` - Retorna todos los estudiantes con todos sus datos

## Estructura de datos de estudiantes

Cada estudiante tiene los siguientes campos:
- `id`: Código único del estudiante
- `name`: Nombre
- `surname`: Apellido  
- `major`: Carrera
- `DOB`: Fecha de nacimiento
- `faculty`: Facultad
- `subjects`: Array de materias con:
  - `identifier`: Código de la materia
  - `group`: Grupo (G-1, G-2, etc.)
  - `name`: Nombre de la materia
  - `schedule`: Objeto con `startTime` y `endTime`

## Instrucciones para ejecutar

### Opción 1: Usando Docker Compose (Recomendado)

```bash
# Construir y ejecutar el contenedor
docker-compose up --build

# Ejecutar en modo detached (background)
docker-compose up -d --build
```

### Opción 2: Usando Docker directamente

```bash
# Construir la imagen
docker build -t flask-app .

# Ejecutar con bind mount (como se mostró en clase)
docker run -d -p 5000:5000 -v $(pwd)/students.json:/app/students.json flask-app
```

### Opción 3: Ejecución local (sin Docker)

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
python3 app.py
```

## Acceder a la API

Una vez que el contenedor esté ejecutándose, puedes acceder a:

- http://localhost:5000/ - Página de inicio
- http://localhost:5000/students/ - Lista completa de estudiantes

## Persistencia de datos

El archivo `students.json` se monta como bind mount, lo que significa que:
- Los cambios en el archivo se reflejan tanto dentro como fuera del contenedor
- Los datos persisten independientemente del ciclo de vida del contenedor
- Puedes editar `students.json` desde el host y los cambios se verán en la API

## Generar nuevos datos

Para regenerar el archivo `students.json` con nuevos datos aleatorios:

```bash
python3 generate_students.py
```

## Verificar funcionamiento

```bash
# Usar curl para probar la API
curl http://localhost:5000/students/

# O abrir en el navegador
open http://localhost:5000/students/
```

## Detener la aplicación

```bash
# Si usas docker-compose
docker-compose down

# Si usas docker directamente
docker stop <container_id>
```
