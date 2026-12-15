# ElectroStock API

API REST para la gestión de inventario de componentes
y productos electrónicos.

## Descripción

ElectroStock API es el backend de un sistema de gestión
de inventario que permite administrar productos,
categorías, proveedores y usuarios.

El proyecto utiliza una arquitectura modular basada
en Flask, facilitando su mantenimiento y escalabilidad.

## Tecnologías utilizadas

- Python
- Flask
- Flask-RESTful
- SQLAlchemy 2.0
- Flask-SQLAlchemy
- Flask-Migrate
- Pydantic v2
- Python-dotenv
- PostgreSQL / SQLite
- Git y GitHub

## Arquitectura del proyecto

```text
electrostock-api/
├── models/
├── schemas/
├── resources/
├── router/
├── utils/
├── migrations/
├── docs/
│   └── GUIA_DESARROLLO.md
├── app.py
├── db.py
├── .env.copy
├── .gitignore
├── requirements.txt
└── README.md
```

## Responsabilidades de cada capa

| Capa | Responsabilidad |
|---|---|
| Models | Definición de tablas y relaciones |
| Schemas | Validación y serialización de datos |
| Resources | Lógica de los endpoints |
| Router | Registro de rutas de la API |
| Utils | Funciones reutilizables |
| Migrations | Control de cambios de la base de datos |
| Docs | Documentación técnica del proyecto |

## Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /api/categorias | Consultar categorías |
| POST | /api/categorias | Crear categoría |
| GET | /api/productos | Consultar productos |
| POST | /api/productos | Crear producto |
| GET | /api/proveedores | Consultar proveedores |
| POST | /api/proveedores | Crear proveedor |
| GET | /api/users | Consultar usuarios |
| POST | /api/users | Crear usuario |

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/alejandrotalu-oss/electrostock-api.git
cd electrostock-api
```

### 2. Crear el entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

Windows (Git Bash):

```bash
source venv/Scripts/activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Crear una copia del archivo de configuración:

```bash
cp .env.copy .env
```

Configurar DATABASE_URL según el motor de base de
datos utilizado.

El archivo .env es local y no debe subirse al repositorio.

### 6. Aplicar las migraciones

```bash
python -m flask --app app db upgrade
```

### 7. Iniciar el servidor

```bash
python app.py
```

URL base:

http://localhost:5000

### 8. Verificar las rutas registradas

```bash
python -m flask --app app routes
```

## Estado del proyecto

Proyecto en desarrollo.

- [x] Arquitectura modular del backend.
- [x] Registro de rutas de categorías.
- [x] Registro de rutas de productos.
- [x] Registro de rutas de proveedores.
- [x] Registro de rutas de usuarios.
- [ ] Completar las operaciones de actualización.
- [ ] Completar las operaciones de eliminación.
- [x] Documentación detallada de la API.
- [ ] Pruebas automatizadas.
- [ ] Integración con el frontend.

## Documentación técnica

- [Documentación de la API](docs/API.md)
- [Guía de desarrollo](docs/GUIA_DESARROLLO.md)

La guía de desarrollo conserva la documentación
original del Flask Boilerplate utilizado como base
para este proyecto.

## Créditos

Proyecto desarrollado a partir del Flask Boilerplate
original de Arnold (arnoldbgm).
