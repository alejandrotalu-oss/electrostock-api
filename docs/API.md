# ElectroStock API - Documentación de endpoints

## 1. Información general

ElectroStock API proporciona servicios REST para la gestión
de productos, categorías, proveedores y usuarios.

### URL base local

`http://127.0.0.1:5000`

La URL corresponde al puerto predeterminado de Flask.

### Formato de comunicación

- Formato de datos: JSON.
- Content-Type: application/json.
- Validación de datos: Pydantic.
- Persistencia: SQLAlchemy.

## 2. Resumen de endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /api/categorias | Listar categorías |
| POST | /api/categorias | Crear categoría |
| GET | /api/productos | Listar productos |
| POST | /api/productos | Crear producto |
| GET | /api/proveedores | Listar proveedores |
| POST | /api/proveedores | Crear proveedor |
| GET | /api/users | Listar usuarios |
| POST | /api/users | Crear usuario |

## 3. Categorías

### GET /api/categorias

Devuelve la lista de categorías registradas.

Respuesta esperada: HTTP 200 OK.

```json
[
  {
    "id": 1,
    "nombre": "Sensores",
    "descripcion": "Sensores electrónicos e industriales"
  }
]
```

### POST /api/categorias

Registra una nueva categoría.

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | 1 a 100 caracteres |
| descripcion | string | No | Máximo 255 caracteres |

Cuerpo de la solicitud:

```json
{
  "nombre": "Sensores",
  "descripcion": "Sensores electrónicos e industriales"
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 1,
  "nombre": "Sensores",
  "descripcion": "Sensores electrónicos e industriales"
}
```

Errores contemplados:

- 400: Datos inválidos.
- 409: La categoría ya existe.

## 4. Proveedores

### GET /api/proveedores

Devuelve la lista de proveedores registrados.

Respuesta esperada: HTTP 200 OK.

```json
[
  {
    "id": 1,
    "nombre": "Electrónica Industrial SAC",
    "ruc": "20123456789",
    "telefono": "999888777",
    "email": "ventas@example.com",
    "direccion": "Arequipa, Perú"
  }
]
```

### POST /api/proveedores

Registra un nuevo proveedor.

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | 1 a 150 caracteres |
| ruc | string | Sí | Exactamente 11 dígitos |
| telefono | string | No | Máximo 20 caracteres |
| email | string | No | Máximo 120 caracteres |
| direccion | string | No | Máximo 255 caracteres |

Cuerpo de la solicitud:

```json
{
  "nombre": "Electrónica Industrial SAC",
  "ruc": "20123456789",
  "telefono": "999888777",
  "email": "ventas@example.com",
  "direccion": "Arequipa, Perú"
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 1,
  "nombre": "Electrónica Industrial SAC",
  "ruc": "20123456789",
  "telefono": "999888777",
  "email": "ventas@example.com",
  "direccion": "Arequipa, Perú"
}
```

Errores contemplados:

- 400: Datos inválidos.
- 409: El RUC del proveedor ya existe.

El resource implementa el manejo de conflictos de
integridad mediante IntegrityError y ejecuta un rollback
de la sesión cuando ocurre un error de base de datos.

## 5. Productos

### GET /api/productos

Devuelve la lista de productos registrados.

Respuesta esperada: HTTP 200 OK.

```json
[
  {
    "id": 1,
    "nombre": "Sensor ultrasónico HC-SR04",
    "codigo": "SEN-001",
    "descripcion": "Sensor de medición de distancia",
    "precio": "12.50",
    "stock": 20,
    "imagen_url": null,
    "categoria_id": 1,
    "proveedor_id": 1
  }
]
```

### POST /api/productos

Registra un nuevo producto asociado a una categoría
y a un proveedor existentes.

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | 1 a 150 caracteres |
| codigo | string | Sí | 1 a 50 caracteres |
| descripcion | string | No | Máximo 500 caracteres |
| precio | decimal | Sí | No negativo, 10 dígitos y hasta 2 decimales |
| stock | integer | No | No negativo, valor predeterminado 0 |
| imagen_url | string | No | Máximo 500 caracteres |
| categoria_id | integer | Sí | Mayor que 0 |
| proveedor_id | integer | Sí | Mayor que 0 |

Cuerpo de la solicitud:

```json
{
  "nombre": "Sensor ultrasónico HC-SR04",
  "codigo": "SEN-001",
  "descripcion": "Sensor de medición de distancia",
  "precio": 12.50,
  "stock": 20,
  "categoria_id": 1,
  "proveedor_id": 1
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 1,
  "nombre": "Sensor ultrasónico HC-SR04",
  "codigo": "SEN-001",
  "descripcion": "Sensor de medición de distancia",
  "precio": "12.50",
  "stock": 20,
  "imagen_url": null,
  "categoria_id": 1,
  "proveedor_id": 1
}
```

Errores contemplados:

| Código | Mensaje |
|---|---|
| 400 | Datos inválidos |
| 404 | La categoría no existe |
| 404 | El proveedor no existe |
| 409 | El código del producto ya existe |
| 409 | Conflicto de integridad en la base de datos |

El resource ejecuta un rollback cuando ocurre
un IntegrityError durante el registro del producto.

Nota: el campo precio utiliza Decimal y se serializa
como una cadena de texto mediante Pydantic en modo JSON.


## 6. Usuarios

### GET /api/users

Devuelve la lista de usuarios registrados.

Respuesta esperada: HTTP 200 OK.

```json
[
  {
    "id": 1,
    "username": "alejo",
    "email": "alejo@example.com"
  }
]
```

Si no existen usuarios registrados, devuelve una
lista vacía con código HTTP 200 OK.

### POST /api/users

Registra un nuevo usuario.

| Campo | Tipo | Obligatorio | Restricciones en base de datos |
|---|---|---|---|
| username | string | Sí | Único, máximo 80 caracteres |
| email | string | Sí | Único, máximo 120 caracteres |

Actualmente, Pydantic valida la presencia y el tipo
de los campos. La validación de campos vacíos,
longitudes máximas y formato del correo electrónico
está pendiente de implementación en el schema.

Cuerpo de la solicitud:

```json
{
  "username": "alejo",
  "email": "alejo@example.com"
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 1,
  "username": "alejo",
  "email": "alejo@example.com"
}
```

Errores contemplados:

| Código | Mensaje |
|---|---|
| 400 | Datos inválidos |
| 409 | El nombre de usuario ya existe |
| 409 | El correo ya existe |
| 409 | Conflicto de integridad en la base de datos |

El resource verifica previamente la existencia del
nombre de usuario y del correo electrónico para
evitar registros duplicados.

También captura excepciones IntegrityError y ejecuta
un rollback de la sesión ante conflictos de integridad
durante el registro.

La serialización de los modelos SQLAlchemy se realiza
mediante Pydantic utilizando from_attributes=True
y model_dump(mode="json").

Los errores de validación de Pydantic se convierten
a estructuras compatibles con JSON.

Se verificaron mediante pruebas HTTP las operaciones
GET y POST, los controles de duplicados y la validación
de campos obligatorios.

El manejo de IntegrityError y rollback fue verificado
mediante una prueba controlada con unittest.mock.
Las pruebas de conflictos reales de integridad y
concurrencia en PostgreSQL quedan pendientes.

El registro de usuarios no constituye por sí mismo
un sistema de autenticación.


## 7. Manejo de errores

Los resources contemplan respuestas de error
mediante un objeto JSON.

Ejemplo de conflicto:

```json
{
  "msg": "La categoría ya existe"
}
```

Para errores de validación de Pydantic, el código
contempla la siguiente estructura general:

```json
{
  "msg": "Datos inválidos",
  "errores": []
}
```

El arreglo errores representa los detalles de validación
generados por Pydantic.

| Código HTTP | Significado |
|---|---|
| 200 | Consulta exitosa |
| 201 | Registro creado |
| 400 | Datos inválidos |
| 404 | Recurso relacionado no encontrado |
| 409 | Conflicto de datos o integridad |

Estos códigos corresponden a las respuestas explícitas
de los resources y no representan todos los posibles
errores del servidor.

## 8. Orden recomendado de registro

Para registrar productos correctamente:

1. Crear una categoría.
2. Crear un proveedor.
3. Obtener los identificadores de ambos registros.
4. Crear un producto utilizando dichos identificadores.
5. Consultar la lista de productos.

Los identificadores de los ejemplos son ilustrativos
y deben reemplazarse por los valores reales.


## 9. Mejoras pendientes

- [ ] Implementar consultas individuales por ID.
- [ ] Implementar actualización de registros.
- [ ] Implementar eliminación de registros.
- [ ] Implementar filtros y paginación.
- [ ] Mejorar la validación de correos electrónicos.
- [ ] Validar campos vacíos y longitudes máximas en usuarios.
- [ ] Validar el formato de las URL de imágenes.
- [x] Revisar el manejo de integridad en proveedores.
- [x] Verificar la serialización de usuarios.
- [x] Implementar el manejo de integridad y rollback en usuarios.
- [x] Verificar el manejo de IntegrityError simulado en usuarios.
- [ ] Verificar conflictos reales de integridad y concurrencia.
- [ ] Implementar autenticación y autorización.
- [ ] Implementar pruebas automatizadas.
- [ ] Integrar la API con el frontend.



## 10. Alcance de la documentación

Esta documentación describe los schemas, resources
y rutas registrados actualmente en ElectroStock API.

Los ejemplos JSON son ilustrativos y representan
las respuestas previstas según el código fuente.

La comprobación efectiva de las respuestas HTTP
requiere pruebas de ejecución de la API.

## 11. Documentación relacionada

- [README principal](../README.md)
- [Guía de desarrollo](GUIA_DESARROLLO.md)
