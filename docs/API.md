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

### Dependencias adicionales de validación

Para la validación del correo electrónico de usuarios
y proveedores mediante EmailStr de Pydantic, se
incorporaron las siguientes dependencias:

- email-validator==2.4.0
- dnspython==2.9.2
- idna==3.22

Las versiones se encuentran registradas en requirements.txt.

La compatibilidad de las dependencias instaladas fue
verificada mediante pip check, sin detectar conflictos.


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

Si no existen proveedores registrados, devuelve una
lista vacía con código HTTP 200 OK.

### POST /api/proveedores

Registra un nuevo proveedor.

#### Validación de campos

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | De 1 a 150 caracteres |
| ruc | string | Sí | Exactamente 11 dígitos del 0 al 9, único |
| telefono | string o null | No | De 1 a 20 caracteres cuando se proporciona |
| email | string (EmailStr) o null | No | Formato válido, máximo 120 caracteres |
| direccion | string o null | No | De 1 a 255 caracteres cuando se proporciona |

El schema ProveedorCreate utiliza Pydantic para validar
la presencia, el tipo, el contenido, el formato y la
longitud de los campos recibidos.

Las restricciones de longitud coinciden con las
definidas en el modelo SQLAlchemy.

El RUC debe enviarse como una cadena de texto y
cumplir el patrón de exactamente 11 dígitos.

#### Normalización de datos

El schema utiliza ConfigDict con la opción
str_strip_whitespace=True para eliminar espacios
externos de los campos de texto.

El tipo EmailStr valida y normaliza el correo
electrónico, incluyendo la eliminación de espacios
externos y la conversión del dominio a minúsculas.

La longitud máxima del correo se verifica después
de su validación y normalización.

La normalización se realiza antes de verificar
duplicados y almacenar los datos.

Los espacios internos de los campos de texto no
se eliminan automáticamente.

Cuerpo de la solicitud:

```json
{
  "nombre": "  Proveedor Validado SAC  ",
  "ruc": "  20900000001  ",
  "telefono": "  +51 999888777  ",
  "email": "  ventas.validado@EXAMPLE.COM  ",
  "direccion": "  Arequipa, Peru  "
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 5,
  "nombre": "Proveedor Validado SAC",
  "ruc": "20900000001",
  "telefono": "+51 999888777",
  "email": "ventas.validado@example.com",
  "direccion": "Arequipa, Peru"
}
```

#### Campos opcionales

Los campos telefono, email y direccion pueden
omitirse o enviarse explícitamente como null.

Cuando se omiten, su valor predeterminado es null.

Las cadenas vacías o compuestas únicamente por
espacios no se consideran valores válidos para
estos campos.

Ejemplo de solicitud con campos opcionales omitidos:

```json
{
  "nombre": "Proveedor Minimo SAC",
  "ruc": "20900000002"
}
```

Respuesta esperada: HTTP 201 Created.

```json
{
  "id": 6,
  "nombre": "Proveedor Minimo SAC",
  "ruc": "20900000002",
  "telefono": null,
  "email": null,
  "direccion": null
}
```

También se admite el envío explícito de valores nulos:

```json
{
  "nombre": "Proveedor Opcional SAC",
  "ruc": "20900000003",
  "telefono": null,
  "email": null,
  "direccion": null
}
```

#### Manejo de errores

| Código | Mensaje |
|---|---|
| 400 | Datos inválidos |
| 409 | El RUC del proveedor ya existe |
| 409 | Conflicto de integridad en la base de datos |

Se contemplan los siguientes escenarios de HTTP 400:

- Campos obligatorios ausentes.
- Tipos de datos incorrectos.
- Nombre vacío o compuesto únicamente por espacios.
- Nombre superior a 150 caracteres.
- RUC con una longitud diferente de 11 dígitos.
- RUC con letras, espacios internos u otros caracteres.
- RUC enviado como un valor numérico.
- Teléfono vacío o compuesto únicamente por espacios.
- Teléfono superior a 20 caracteres.
- Correo electrónico vacío.
- Formato de correo electrónico inválido.
- Correo electrónico superior a 120 caracteres.
- Dirección vacía o compuesta únicamente por espacios.
- Dirección superior a 255 caracteres.

Cuando existen varios campos inválidos, la respuesta
puede incluir múltiples errores de validación.

Los errores de Pydantic se convierten a estructuras
compatibles con JSON mediante json.loads(e.json()).

Se verificó la devolución simultánea de errores
correspondientes a los cinco campos del proveedor.

#### Control de duplicados e integridad

El resource verifica previamente la existencia del
RUC normalizado para evitar registros duplicados.

Se verificó el rechazo de duplicados correspondientes
a proveedores antiguos y nuevos.

También se comprobó que agregar espacios externos
a un RUC existente no permite eludir el control
de duplicados.

La validación de Pydantic se realiza antes de
consultar la existencia del RUC.

Si una solicitud contiene un RUC existente y otros
campos inválidos, devuelve HTTP 400 antes de
realizar el control de duplicados.

El resource captura excepciones IntegrityError y
ejecuta un rollback de la sesión ante conflictos
de integridad durante el registro.

Cuando el conflicto corresponde a la restricción
proveedores_ruc_key, devuelve HTTP 409 con el
mensaje "El RUC del proveedor ya existe".

Para otros conflictos de integridad contemplados,
devuelve HTTP 409 con el mensaje
"Conflicto de integridad en la base de datos".

#### Serialización de respuestas

La serialización de los modelos SQLAlchemy se realiza
mediante Pydantic utilizando from_attributes=True
y model_dump(mode="json").

El schema ProveedorResponse conserva los campos id,
nombre, ruc, telefono, email y direccion.

El campo email de ProveedorResponse se mantiene
como una cadena de texto opcional para conservar
la compatibilidad con registros históricos.

#### Pruebas realizadas

Durante el fortalecimiento de la validación de
proveedores se realizaron las siguientes pruebas:

| Tipo de prueba | Realizadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Validación directa de Pydantic | 40 | 40 | 0 |
| Pruebas HTTP | 13 | 13 | 0 |
| Pruebas de regresión | 6 | 6 | 0 |
| Total | 59 | 59 | 0 |

Porcentaje de éxito: 100%.

Se verificaron los siguientes comportamientos:

- Validación de campos obligatorios.
- Validación de tipos de datos.
- Validación de valores límite.
- Rechazo de cadenas vacías.
- Rechazo de cadenas compuestas únicamente por espacios.
- Validación del patrón del RUC.
- Validación del formato del correo electrónico.
- Normalización de espacios externos.
- Normalización del dominio del correo electrónico.
- Normalización simultánea de los cinco campos.
- Aceptación de campos opcionales omitidos.
- Aceptación de campos opcionales nulos.
- Serialización de errores de validación.
- Devolución simultánea de múltiples errores.
- Persistencia de datos normalizados en PostgreSQL.
- Control de duplicados después de la normalización.
- Prioridad de validación sobre el control de duplicados.
- Conservación de los registros existentes.

Durante las pruebas HTTP se crearon tres proveedores
de prueba y se verificó su persistencia mediante GET.

Las pruebas de regresión no generaron nuevos registros
ni modificaciones observables en los existentes.

#### Limitaciones y consideraciones

- El RUC se valida estructuralmente, pero no se
  verifica su existencia o estado tributario ante SUNAT.
- No se valida el dígito verificador del RUC.
- No se exige un formato telefónico específico.
- EmailStr valida el formato del correo electrónico,
  pero no garantiza la existencia real del buzón.
- La normalización del dominio no implica que todo
  el correo sea insensible a mayúsculas y minúsculas.
- Los registros históricos no se normalizan
  automáticamente.
- Las pruebas de conflictos reales de integridad y
  concurrencia en PostgreSQL quedan pendientes.
- Las pruebas de esta etapa no fuerzan excepciones
  IntegrityError en el resource de proveedores.
- Las pruebas realizadas todavía no forman parte
  de una suite permanente de pruebas automatizadas.
- No se modificó el modelo SQLAlchemy, por lo que
  esta etapa no requiere migraciones de base de datos.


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

#### Validación de campos

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| username | string | Sí | De 1 a 80 caracteres, único |
| email | string (EmailStr) | Sí | Formato válido, máximo 120 caracteres, único |

El schema UserCreate utiliza Pydantic para validar
la presencia, el tipo, el contenido y la longitud
de los campos recibidos.

Las restricciones de longitud coinciden con las
definidas en el modelo SQLAlchemy.

La unicidad se verifica mediante el resource y las
restricciones de la base de datos.

#### Normalización de datos

El schema utiliza ConfigDict con la opción
str_strip_whitespace=True para eliminar espacios
externos del nombre de usuario.

El tipo EmailStr valida y normaliza el correo
electrónico, incluyendo la eliminación de espacios
externos y la conversión del dominio a minúsculas.

La longitud máxima del correo se verifica después
de su validación y normalización.

La normalización se realiza antes de verificar
duplicados y almacenar los datos.

Cuerpo de la solicitud:

```json
{
  "username": "  alejo  ",
  "email": "  alejo@EXAMPLE.COM  "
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

#### Manejo de errores

| Código | Mensaje |
|---|---|
| 400 | Datos inválidos |
| 409 | El nombre de usuario ya existe |
| 409 | El correo ya existe |
| 409 | Conflicto de integridad en la base de datos |

Se contemplan los siguientes escenarios de HTTP 400:

- Campos obligatorios ausentes.
- Tipos de datos incorrectos.
- Nombre de usuario vacío.
- Nombre de usuario compuesto únicamente por espacios.
- Nombre de usuario superior a 80 caracteres.
- Correo electrónico vacío.
- Formato de correo electrónico inválido.
- Correo electrónico superior a 120 caracteres.

Cuando existen varios campos inválidos, la respuesta
puede incluir múltiples errores de validación.

Los errores de Pydantic se convierten a estructuras
compatibles con JSON mediante json.loads(e.json()).

#### Control de duplicados e integridad

El resource verifica previamente la existencia del
nombre de usuario y del correo electrónico normalizados
para evitar registros duplicados.

Se verificó el rechazo de duplicados cuando los datos
recibidos contienen espacios externos o cuando el
dominio del correo electrónico contiene mayúsculas.

También captura excepciones IntegrityError y ejecuta
un rollback de la sesión ante conflictos de integridad
durante el registro.

#### Serialización de respuestas

La serialización de los modelos SQLAlchemy se realiza
mediante Pydantic utilizando from_attributes=True
y model_dump(mode="json").

El schema UserResponse conserva los campos id,
username y email.

#### Pruebas realizadas

Durante el fortalecimiento de la validación de usuarios
se realizaron las siguientes pruebas:

| Tipo de prueba | Realizadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Validación directa de Pydantic | 15 | 15 | 0 |
| Pruebas HTTP | 9 | 9 | 0 |
| Pruebas de regresión | 7 | 7 | 0 |
| Total | 31 | 31 | 0 |

Porcentaje de éxito: 100%.

Se verificaron los siguientes comportamientos:

- Validación de campos obligatorios.
- Validación de tipos de datos.
- Rechazo de campos vacíos.
- Validación de valores límite.
- Validación del formato del correo electrónico.
- Normalización de espacios externos.
- Normalización del dominio del correo electrónico.
- Serialización de errores de validación.
- Persistencia de datos normalizados.
- Control de duplicados después de la normalización.
- Conservación de los registros existentes.

El manejo de IntegrityError y rollback también fue
verificado en una etapa anterior mediante una prueba
controlada con unittest.mock.

#### Limitaciones y consideraciones

- EmailStr valida el formato del correo electrónico,
  pero no garantiza la existencia real del buzón.
- La normalización del dominio no implica que todo
  el correo sea insensible a mayúsculas y minúsculas.
- Los registros históricos no se normalizan
  automáticamente.
- Las pruebas de conflictos reales de integridad y
  concurrencia en PostgreSQL quedan pendientes.
- Las pruebas realizadas todavía no forman parte
  de una suite permanente de pruebas automatizadas.
- El registro de usuarios no constituye por sí mismo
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
- [x] Mejorar la validación del correo electrónico en usuarios.
- [x] Validar campos vacíos y longitudes máximas en usuarios.
- [x] Implementar la normalización de datos en usuarios.
- [x] Incorporar las dependencias de validación de correo.
- [x] Verificar las validaciones directas de Pydantic en usuarios.
- [x] Verificar las validaciones HTTP en usuarios.
- [x] Verificar regresiones después de fortalecer UserCreate.
- [x] Mejorar la validación del correo electrónico en proveedores.
- [x] Validar campos vacíos y longitudes máximas en proveedores.
- [x] Implementar la normalización de datos en proveedores.
- [x] Validar los campos opcionales de proveedores.
- [x] Mejorar la serialización de errores de proveedores.
- [x] Verificar las validaciones directas de Pydantic en proveedores.
- [x] Verificar las validaciones HTTP en proveedores.
- [x] Verificar regresiones después de fortalecer ProveedorCreate.
- [x] Verificar el control de RUC duplicado después de la normalización.
- [ ] Revisar la normalización de registros históricos de usuarios.
- [ ] Revisar la normalización de registros históricos de proveedores.
- [ ] Validar el formato de las URL de imágenes.
- [x] Revisar el manejo de integridad en proveedores.
- [x] Verificar la serialización de usuarios.
- [x] Implementar el manejo de integridad y rollback en usuarios.
- [x] Verificar el manejo de IntegrityError simulado en usuarios.
- [ ] Verificar el manejo de IntegrityError simulado en proveedores.
- [ ] Verificar conflictos reales de integridad y concurrencia.
- [ ] Implementar autenticación y autorización.
- [ ] Implementar una suite permanente de pruebas automatizadas.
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
