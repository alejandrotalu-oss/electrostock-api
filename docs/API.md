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

### Herramientas de validación de productos

El fortalecimiento del schema ProductoCreate utiliza
las siguientes herramientas de Pydantic 2.13.4:

- ConfigDict: normalización de cadenas de texto.
- Field: restricciones de tipos, longitudes y valores.
- HttpUrl: validación de URL HTTP y HTTPS.
- TypeAdapter: validación y normalización de URL.
- field_validator: validaciones personalizadas.

Para la representación monetaria se utiliza Decimal,
disponible en la biblioteca estándar de Python.

Estas mejoras no requieren dependencias adicionales
ni modificaciones en requirements.txt.

La disponibilidad de las herramientas y la compatibilidad
de las dependencias fueron verificadas correctamente.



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

Respuesta: HTTP 200 OK.

Ejemplo de un registro obtenido durante las pruebas:

```json
[
  {
    "id": 4,
    "nombre": "Motor DC Validado",
    "codigo": "MOT-VAL-001",
    "descripcion": "Motor industrial de corriente continua",
    "precio": "125.50",
    "stock": 15,
    "imagen_url": "https://example.com/motor.jpg",
    "categoria_id": 2,
    "proveedor_id": 5
  }
]
```

El ejemplo representa un elemento de la lista de
productos obtenida durante las pruebas de integración.

### POST /api/productos

Registra un nuevo producto asociado a una categoría
y a un proveedor existentes.

#### Validación de campos

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | 1 a 150 caracteres |
| codigo | string | Sí | 1 a 50 caracteres, único |
| descripcion | string o null | No | 1 a 500 caracteres si se proporciona |
| precio | decimal | Sí | Finito, no negativo, máximo 10 dígitos y 2 decimales |
| stock | integer | No | Entero estricto entre 0 y 2147483647, predeterminado 0 |
| imagen_url | string o null | No | URL HTTP o HTTPS, máximo 500 caracteres |
| categoria_id | integer | Sí | Entero estricto entre 1 y 2147483647 |
| proveedor_id | integer | Sí | Entero estricto entre 1 y 2147483647 |

Las restricciones de longitud y rango son compatibles
con los tipos de datos definidos en el modelo SQLAlchemy.

Los identificadores de categoría y proveedor deben
corresponder a registros existentes.

#### Normalización de datos

ProductoCreate utiliza ConfigDict con
str_strip_whitespace=True para eliminar espacios
externos de las cadenas de texto.

La normalización se aplica a:

- nombre.
- codigo.
- descripcion.
- imagen_url.

Las cadenas vacías o compuestas únicamente por espacios
son rechazadas.

El código del producto conserva sus mayúsculas y
minúsculas originales.

Ejemplo de solicitud con datos que requieren normalización:

```json
{
  "nombre": "  Motor DC Validado  ",
  "codigo": "  MOT-VAL-001  ",
  "descripcion": "  Motor industrial de corriente continua  ",
  "precio": "125.50",
  "stock": 15,
  "imagen_url": "  https://EXAMPLE.COM/motor.jpg  ",
  "categoria_id": 2,
  "proveedor_id": 5
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 4,
  "nombre": "Motor DC Validado",
  "codigo": "MOT-VAL-001",
  "descripcion": "Motor industrial de corriente continua",
  "precio": "125.50",
  "stock": 15,
  "imagen_url": "https://example.com/motor.jpg",
  "categoria_id": 2,
  "proveedor_id": 5
}
```

La normalización se realiza antes de comprobar
la existencia de códigos duplicados.

#### Validación monetaria

El campo precio utiliza Decimal para representar
valores monetarios.

Las restricciones implementadas son:

- Valor mínimo: 0.00.
- Valor máximo: 99999999.99.
- Máximo de 10 dígitos.
- Máximo de 2 posiciones decimales significativas.
- No se permiten valores negativos.
- No se permiten valores no finitos.
- No se permiten valores booleanos.

El schema admite números JSON y cadenas numéricas
compatibles con Decimal.

Ejemplos:

| Valor | Resultado |
|---|---|
| 25 | Aceptado |
| 25.50 | Aceptado |
| "25.50" | Aceptado |
| 0 | Aceptado |
| "99999999.99" | Aceptado |
| "100000000.00" | Rechazado |
| -0.01 | Rechazado |
| 12.345 | Rechazado |
| "NaN" | Rechazado |
| "Infinity" | Rechazado |
| true | Rechazado |

El modelo SQLAlchemy utiliza Numeric(10, 2)
para almacenar el precio en PostgreSQL.

Durante las pruebas de integración se verificó
el almacenamiento del valor mínimo y máximo.

#### Validación estricta de enteros

Los campos stock, categoria_id y proveedor_id
utilizan strict=True.

El límite superior se define mediante la constante:

```python
MAX_POSTGRES_INTEGER = 2_147_483_647
```

Este valor corresponde al máximo de un INTEGER
de 32 bits con signo en PostgreSQL.

El stock admite valores desde 0 hasta el límite superior.

Los identificadores de categoría y proveedor admiten
valores desde 1 hasta el límite superior.

No se aceptan cadenas numéricas, números decimales
ni valores booleanos en estos campos.

Ejemplos para stock:

| Valor | Resultado |
|---|---|
| 20 | Aceptado |
| 0 | Aceptado |
| 2147483647 | Aceptado |
| 2147483648 | Rechazado |
| -1 | Rechazado |
| "20" | Rechazado |
| 20.0 | Rechazado |
| 20.5 | Rechazado |
| true | Rechazado |

La existencia de categorías y proveedores se comprueba
posteriormente mediante SQLAlchemy.

#### Validación y normalización de URL

El campo imagen_url admite una cadena de texto
o un valor null.

La validación utiliza TypeAdapter con HttpUrl
y un field_validator personalizado.

Se aplican las siguientes reglas:

- Solo se permiten URL HTTP y HTTPS.
- No se permiten rutas relativas.
- No se permiten cadenas vacías.
- La longitud máxima inicial es de 500 caracteres.
- La URL se normaliza mediante HttpUrl.
- La URL normalizada se convierte nuevamente a str.
- La longitud final no debe superar los 500 caracteres.

Ejemplos:

| URL | Resultado |
|---|---|
| https://example.com/motor.jpg | Aceptada |
| http://example.com/motor.png | Aceptada |
| https://example.com/imagen?id=10 | Aceptada |
| ftp://example.com/motor.jpg | Rechazada |
| /imagenes/motor.jpg | Rechazada |
| motor.jpg | Rechazada |
| javascript:alert(1) | Rechazada |

Si la URL supera los 500 caracteres después de
normalizarse, se genera un error de validación
con el siguiente mensaje:

```text
La URL normalizada no debe superar los 500 caracteres
```

La conversión final a str permite conservar
la compatibilidad con la columna String(500)
del modelo SQLAlchemy.

#### Campos opcionales

Los campos opcionales son:

- descripcion: valor predeterminado null.
- stock: valor predeterminado 0.
- imagen_url: valor predeterminado null.

La descripción y la URL pueden omitirse o enviarse
explícitamente como null.

El stock puede omitirse, pero no admite null.

Ejemplo de solicitud con campos opcionales omitidos:

```json
{
  "nombre": "Sensor Minimo",
  "codigo": "SEN-VAL-002",
  "precio": 25.5,
  "categoria_id": 1,
  "proveedor_id": 6
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 5,
  "nombre": "Sensor Minimo",
  "codigo": "SEN-VAL-002",
  "descripcion": null,
  "precio": "25.50",
  "stock": 0,
  "imagen_url": null,
  "categoria_id": 1,
  "proveedor_id": 6
}
```

Ejemplo de solicitud con valores nulos explícitos:

```json
{
  "nombre": "Sensor Opcional",
  "codigo": "SEN-VAL-003",
  "descripcion": null,
  "precio": 0,
  "stock": 0,
  "imagen_url": null,
  "categoria_id": 1,
  "proveedor_id": 7
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 6,
  "nombre": "Sensor Opcional",
  "codigo": "SEN-VAL-003",
  "descripcion": null,
  "precio": "0.00",
  "stock": 0,
  "imagen_url": null,
  "categoria_id": 1,
  "proveedor_id": 7
}
```

#### Manejo de errores

| Código HTTP | Mensaje |
|---|---|
| 400 | Datos inválidos |
| 404 | La categoría no existe |
| 404 | El proveedor no existe |
| 409 | El código del producto ya existe |
| 409 | Conflicto de integridad en la base de datos |

Los errores de Pydantic se serializan mediante:

```python
json.loads(e.json())
```

Esto permite devolver detalles de validación que
contienen valores Decimal y errores personalizados.

Ejemplo de una respuesta HTTP 400:

```json
{
  "msg": "Datos inválidos",
  "errores": [
    {
      "type": "greater_than_equal",
      "loc": ["precio"],
      "msg": "Input should be greater than or equal to 0",
      "input": -50,
      "ctx": {
        "ge": "0"
      },
      "url": "https://errors.pydantic.dev/2.13/v/greater_than_equal"
    }
  ]
}
```

La API puede devolver múltiples errores de validación
en una misma respuesta.

Durante las pruebas HTTP se verificó una solicitud
con los ocho campos inválidos simultáneamente,
obteniendo ocho errores y HTTP 400.

#### Control de duplicados e integridad

El código del producto se comprueba después de
la normalización realizada por Pydantic.

El orden de las validaciones es:

1. Validación de datos mediante ProductoCreate.
2. Comprobación de código duplicado.
3. Comprobación de existencia de categoría.
4. Comprobación de existencia de proveedor.
5. Registro del producto en la base de datos.
6. Serialización de la respuesta.

Si se detecta un código duplicado, se devuelve
HTTP 409 Conflict.

Si la categoría o el proveedor no existen,
se devuelve HTTP 404 Not Found.

Cuando ocurre un IntegrityError durante la
persistencia, el resource ejecuta:

```python
db.session.rollback()
```

Posteriormente devuelve HTTP 409 con el mensaje:

```json
{
  "msg": "Conflicto de integridad en la base de datos"
}
```

El manejo de IntegrityError se conserva sin cambios.

#### Serialización de respuestas

ProductoResponse mantiene la estructura original
de las respuestas del módulo.

Los objetos SQLAlchemy se convierten mediante:

```python
ProductoResponse.model_validate(
    producto, from_attributes=True
).model_dump(mode="json")
```

El precio se serializa como una cadena de texto.

Durante las pruebas de persistencia se verificaron
las siguientes representaciones:

- "125.50".
- "25.50".
- "0.00".
- "99999999.99".

No se modificaron los tipos de respuesta existentes.

#### Pruebas realizadas

Se ejecutaron 100 pruebas correspondientes al
fortalecimiento del módulo de productos.

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Validaciones directas de Pydantic | 70 | 70 | 0 |
| Pruebas HTTP | 20 | 20 | 0 |
| Pruebas de regresión | 10 | 10 | 0 |
| Total | 100 | 100 | 0 |

Resultado: 100 % de las pruebas ejecutadas superadas.

Las pruebas directas de Pydantic se distribuyeron
de la siguiente manera:

| Grupo de validación | Pruebas superadas |
|---|---:|
| Nombre | 7 |
| Código | 8 |
| Descripción | 7 |
| Precio | 12 |
| Stock | 9 |
| Imagen URL | 13 |
| Categoría ID | 5 |
| Proveedor ID | 5 |
| Validaciones generales | 4 |
| Total | 70 |

Las pruebas HTTP incluyeron:

- 3 consultas iniciales.
- 12 solicitudes con datos inválidos.
- 4 inserciones de productos válidos.
- 1 consulta final de persistencia.

Se verificó una inserción con los siguientes
valores máximos:

| Campo | Valor |
|---|---|
| Nombre | 150 caracteres |
| Código | 50 caracteres |
| Descripción | 500 caracteres |
| Precio | 99999999.99 |
| Stock | 2147483647 |
| Imagen URL | 500 caracteres |

La inserción devolvió HTTP 201 Created y el
producto fue recuperado posteriormente mediante GET.

Las pruebas de regresión incluyeron:

| Prueba | Resultado HTTP |
|---|---:|
| Código duplicado original | 409 |
| Código duplicado nuevo | 409 |
| Código duplicado con espacios externos | 409 |
| Categoría inexistente | 404 |
| Proveedor inexistente | 404 |
| Código duplicado y precio inválido | 400 |
| Código duplicado y categoría inexistente | 409 |
| Categoría y proveedor inexistentes | 404 |
| Campos obligatorios ausentes | 400 |
| Consulta final de productos | 200 |

La consulta final devolvió los seis productos
esperados, conservando los registros originales
y los cuatro productos de prueba.

No se observaron inserciones accidentales durante
las solicitudes inválidas y las pruebas de regresión.

#### Limitaciones y consideraciones

- La validación de URL comprueba su formato,
  pero no garantiza que el recurso exista,
  corresponda a una imagen o pueda descargarse.
- La validación de URL no constituye una protección
  completa contra solicitudes SSRF.
- No se realizan solicitudes de red para validar
  las imágenes.
- No se ha revisado la normalización de los
  registros históricos de productos.
- No se ha verificado la unicidad de códigos
  con diferencias de mayúsculas y minúsculas.
- Los enteros estrictos y el rechazo de cadenas
  opcionales vacías modifican el contrato de entrada.
- No se ha comprobado el manejo de IntegrityError
  simulado en productos durante esta etapa.
- No se han realizado pruebas reales de concurrencia.
- Las pruebas ejecutadas no constituyen una suite
  permanente ni una cobertura exhaustiva.
- Los cuatro productos de prueba permanecen
  temporalmente en la base de datos de desarrollo.
- El producto con precio y stock máximos no
  representa un registro real de inventario.
- No se modificaron el modelo SQLAlchemy,
  el resource ni las dependencias.
- No se requirieron migraciones de base de datos.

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

- [x] Validar el formato de las URL de imágenes.
- [x] Validar campos vacíos y longitudes máximas en productos.
- [x] Implementar la normalización de datos en productos.
- [x] Validar los campos opcionales de productos.
- [x] Fortalecer la validación monetaria de productos.
- [x] Implementar la validación estricta de campos enteros.
- [x] Verificar los límites de almacenamiento de productos en PostgreSQL.
- [x] Verificar la longitud de las URL después de normalizarlas.
- [x] Verificar las validaciones directas de Pydantic en productos.
- [x] Verificar las validaciones HTTP en productos.
- [x] Verificar regresiones después de fortalecer ProductoCreate.
- [x] Verificar códigos duplicados después de la normalización.
- [x] Verificar la prioridad de las validaciones de productos.
- [ ] Revisar la normalización de registros históricos de productos.
- [ ] Verificar el manejo de IntegrityError simulado en productos.
- [ ] Retirar de forma controlada los registros de prueba.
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

Los ejemplos JSON pueden ser ilustrativos o corresponder
a respuestas obtenidas durante las pruebas de ejecución.

Los identificadores generados por la base de datos
pueden variar según el entorno y los registros existentes.

### Balance acumulado de pruebas de fortalecimiento

| Módulo | Pydantic | HTTP | Regresión | Total |
|---|---:|---:|---:|---:|
| Usuarios | 15 | 9 | 7 | 31 |
| Proveedores | 40 | 13 | 6 | 59 |
| Productos | 70 | 20 | 10 | 100 |
| Total | 125 | 42 | 23 | 190 |

Resumen de resultados:

- Pruebas ejecutadas: 190.
- Pruebas superadas: 190.
- Pruebas fallidas: 0.
- Porcentaje de éxito: 100 %.

Este balance corresponde a las etapas de fortalecimiento
de los módulos de usuarios, proveedores y productos.

No incluye las verificaciones preliminares de herramientas
ni otras pruebas realizadas en etapas anteriores.

Los resultados corresponden al entorno de desarrollo
en el momento de ejecutar las pruebas.

El porcentaje de éxito representa las pruebas ejecutadas
y no equivale a una cobertura completa del código.

Todavía se encuentra pendiente la implementación
de una suite permanente de pruebas automatizadas.

## 11. Documentación relacionada

- [README principal](../README.md)
- [Guía de desarrollo](GUIA_DESARROLLO.md)
