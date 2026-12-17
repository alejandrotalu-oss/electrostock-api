# ElectroStock API - Documentación de endpoints

## 1. Información general

ElectroStock API proporciona servicios REST para la gestión
de productos, categorías, proveedores y usuarios.
También incorpora almacenamiento de imágenes
de productos mediante Cloudinary.

### URL base local

`http://127.0.0.1:5000`

La URL corresponde al puerto predeterminado de Flask.

### Formato de comunicación

- Formato de datos CRUD: JSON.
- Content-Type CRUD: application/json.
- Carga de imágenes: multipart/form-data.
- Autenticación de imágenes: JWT mediante Bearer token.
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

### Herramientas de validación de categorías

El fortalecimiento del schema CategoriaCreate utiliza
las siguientes herramientas de Pydantic 2.13.4:

- ConfigDict: normalización de cadenas de texto.
- Field: restricciones de longitud y obligatoriedad.
- ValidationError: identificación de datos inválidos.

Para mejorar el manejo de errores en CategoriaResource
se utilizan las siguientes herramientas:

- json.loads y ValidationError.json: serialización de errores.
- IntegrityError de SQLAlchemy: captura de errores de integridad.
- db.session.rollback: reversión de la sesión ante conflictos.

Las pruebas controladas de integridad utilizan:

- unittest.mock: simulación de excepciones y verificación de llamadas.
- uuid: generación de identificadores únicos de prueba.
- Flask test_client: ejecución interna de solicitudes HTTP.

Estas herramientas se encuentran disponibles en las
dependencias existentes o en la biblioteca estándar de Python.

No se requieren nuevas dependencias, modificaciones
en requirements.txt ni migraciones de base de datos.

### Dependencias de almacenamiento de imágenes

- cloudinary==1.48.0
- pillow==13.0.0
- Flask-JWT-Extended==4.7.4

Cloudinary gestiona el almacenamiento remoto de imágenes.
Pillow valida el contenido binario y las dimensiones.
Flask-JWT-Extended protege el endpoint de carga.

La configuración se realiza mediante variables de entorno.
Consultar la sección 12 para el contrato completo.

## 2. Resumen de endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /api/categorias | Listar categorías |
| POST | /api/categorias | Crear categoría |
| GET | /api/categorias/{id} | Consultar categoría por ID |
| PUT | /api/categorias/{id} | Actualizar categoría por ID |
| DELETE | /api/categorias/{id} | Eliminar categoría por ID |
| GET | /api/productos | Listar productos |
| POST | /api/productos | Crear producto |
| GET | /api/productos/{id} | Consultar producto por ID |
| PUT | /api/productos/{id} | Actualizar producto por ID |
| DELETE | /api/productos/{id} | Eliminar producto por ID |
| GET | /api/proveedores | Listar proveedores |
| POST | /api/proveedores | Crear proveedor |
| GET | /api/proveedores/{id} | Consultar proveedor por ID |
| PUT | /api/proveedores/{id} | Actualizar proveedor por ID |
| DELETE | /api/proveedores/{id} | Eliminar proveedor por ID |
| GET | /api/users | Listar usuarios |
| POST | /api/users | Crear usuario |
| GET | /api/users/{id} | Consultar usuario por ID |
| PUT | /api/users/{id} | Actualizar usuario por ID |
| DELETE | /api/users/{id} | Eliminar usuario por ID |
| POST | /api/imagenes | Almacenar imagen de producto mediante JWT |

## 3. Categorías

El módulo de categorías permite consultar y registrar
las clasificaciones utilizadas por los productos
de ElectroStock API.

### GET /api/categorias

Devuelve la lista de categorías registradas.

Respuesta esperada: HTTP 200 OK.

Ejemplo obtenido durante las pruebas de ejecución:

```json
[
  {
    "id": 1,
    "nombre": "Sensores",
    "descripcion": "Sensores industriales y electronicos"
  },
  {
    "id": 2,
    "nombre": "Actuadores",
    "descripcion": "Actuadores electricos y electromecanicos"
  }
]
```

### GET /api/categorias/{id}

Devuelve una categoria especifica mediante su identificador.

#### Parametros de ruta

| Parametro | Tipo | Obligatorio | Validacion |
|---|---|---|---|
| id | integer | Si | Entre 1 y 2147483647 |

La solicitud no requiere un cuerpo JSON.

La ruta registrada en Flask es `/api/categorias/<int:id>`.

#### Ejemplo de consulta

Solicitud: `GET /api/categorias/1`.

Respuesta obtenida: HTTP 200 OK.

    {
        "id": 1,
        "nombre": "Sensores",
        "descripcion": "Sensores industriales y electronicos"
    }

La respuesta contiene un objeto JSON individual.
Los campos opcionales conservan su valor null.

#### Codigos de respuesta HTTP

| Codigo | Condicion |
|---|---|
| 200 | Categoria encontrada |
| 400 | Identificador entero fuera del rango |
| 404 | Categoria inexistente |
| 404 | Formato rechazado por el enrutador |
| 405 | Metodo HTTP no permitido |

#### Validacion del identificador

| Identificador | HTTP | Comportamiento |
|---|---:|---|
| 1 | 200 | Categoria existente |
| 999999 | 404 | Categoria inexistente |
| 2147483647 | 404 | Limite valido sin registro |
| 0 | 400 | Fuera del rango |
| 2147483648 | 400 | Superior al limite |
| 99999999999999999999 | 400 | Entero extremadamente grande |
| -1 | 404 | Rechazado por Flask |
| abc | 404 | Rechazado por Flask |
| 1.5 | 404 | Rechazado por Flask |
| 001 | 200 | Convertido al entero 1 |

#### Implementacion tecnica

CategoriaDetailResource es independiente de CategoriaResource.

El rango del identificador se valida antes de ejecutar
el metodo de consulta de SQLAlchemy.

La recuperacion por clave primaria utiliza:

    categoria = db.session.get(Categoria, id)

La respuesta se serializa mediante CategoriaResponse:

    CategoriaResponse.model_validate(
        categoria, from_attributes=True
    ).model_dump(mode="json")

El limite superior corresponde al tipo INTEGER
de PostgreSQL: 2147483647.

#### Manejo de errores

Categoria inexistente: HTTP 404.

    {"msg": "La categoría no existe"}

Identificador fuera del rango: HTTP 400.

    {"msg": "El ID debe estar entre 1 y 2147483647"}

Los formatos incompatibles son rechazados por Flask.
Durante las pruebas devolvieron HTTP 404 con contenido HTML.

#### Metodos HTTP

El endpoint individual implementa GET.

Flask habilita automaticamente HEAD y OPTIONS.

Una solicitud POST al endpoint individual devuelve HTTP 405.

Cabecera Allow obtenida: OPTIONS, GET, HEAD.

La actualizacion mediante PUT y la eliminacion mediante DELETE
ya se encuentran implementadas.
La actualizacion parcial mediante PATCH permanece pendiente.

Las verificaciones anteriores corresponden al estado
del endpoint durante la implementacion de GET individual.
Actualmente la ruta admite GET, PUT, DELETE, HEAD y OPTIONS.

### PUT /api/categorias/{id}

Actualiza los campos editables de una categoria existente
mediante una operacion de reemplazo completo.

La actualizacion conserva el identificador de la categoria
y las relaciones con los productos asociados.

#### Parametros de ruta

| Parametro | Tipo | Obligatorio | Descripcion |
|---|---|---|---|
| id | integer | Si | Identificador de la categoria |

El identificador debe estar comprendido entre
1 y 2147483647, inclusive.

#### Cabeceras

~~~http
Content-Type: application/json
~~~

Tambien se admiten tipos de contenido compatibles
con JSON, como application/vnd.electrostock+json.

#### Cuerpo de la solicitud

| Campo | Tipo | Obligatorio | Validacion |
|---|---|---|---|
| nombre | string | Si | Entre 1 y 100 caracteres |
| descripcion | string o null | No | Entre 1 y 255 caracteres cuando no es null |

Reglas de actualizacion:

- El nombre es obligatorio y no admite null.
- Se eliminan los espacios exteriores de los textos.
- No se admiten cadenas vacias.
- La descripcion puede establecerse en null.
- Omitir la descripcion establece su valor en null.
- Se conserva el uso de mayusculas y minusculas.
- No se admiten campos adicionales.
- No se permite modificar el identificador.
- El nombre debe ser unico entre las categorias.
- Se permite conservar el nombre de la propia categoria.
- No se crean registros cuando el ID no existe.

#### Ejemplo de solicitud

~~~http
PUT /api/categorias/3
Content-Type: application/json
~~~

~~~json
{
    "nombre": "Automatizacion Industrial Actualizada",
    "descripcion": "Categoria actualizada mediante PUT"
}
~~~

#### Respuesta exitosa

HTTP 200 OK.

~~~json
{
    "id": 3,
    "nombre": "Automatizacion Industrial Actualizada",
    "descripcion": "Categoria actualizada mediante PUT"
}
~~~

La respuesta contiene el registro actualizado
y serializado mediante CategoriaResponse.

#### Actualizacion con descripcion omitida

~~~json
{
    "nombre": "Automatizacion Industrial Actualizada"
}
~~~

En este caso, la descripcion se establece en null.

PUT realiza un reemplazo completo de los campos editables.
No debe confundirse con una actualizacion parcial mediante
PATCH, metodo que todavia no esta implementado.

#### Codigos de respuesta

| Codigo | Descripcion |
|---|---|
| 200 | Categoria actualizada correctamente |
| 400 | ID fuera de rango, JSON invalido o datos invalidos |
| 404 | Categoria inexistente o ruta no valida |
| 409 | Nombre duplicado o conflicto de integridad |
| 415 | Tipo de contenido no compatible con JSON |

#### Ejemplos de errores

Identificador fuera de rango: HTTP 400.

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

JSON mal formado o cuerpo JSON vacio: HTTP 400.

~~~json
{
    "msg": "JSON inválido"
}
~~~

Los errores de validacion de Pydantic devuelven
HTTP 400 con el mensaje "Datos inválidos"
y una lista de errores en el campo errores.

Categoria inexistente: HTTP 404.

~~~json
{
    "msg": "La categoría no existe"
}
~~~

Nombre duplicado: HTTP 409.

~~~json
{
    "msg": "La categoría ya existe"
}
~~~

Conflicto de integridad generico: HTTP 409.

~~~json
{
    "msg": "Conflicto de integridad en la base de datos"
}
~~~

Tipo de contenido incorrecto o ausente: HTTP 415.

~~~json
{
    "msg": "El Content-Type debe ser application/json"
}
~~~

Aunque el mensaje menciona application/json,
Flask tambien admite tipos application/*+json.

#### Comportamiento de los identificadores

| ID solicitado | Resultado |
|---|---|
| 3 | HTTP 200 con datos validos |
| 0 | HTTP 400 |
| 2147483648 | HTTP 400 |
| 999999 | HTTP 404 si no existe |
| 2147483647 | HTTP 404 si no existe |
| -1 | HTTP 404 generado por el router |
| abc | HTTP 404 generado por el router |
| 1.5 | HTTP 404 generado por el router |
| 001 | Se interpreta como el identificador 1 |

Los identificadores negativos, alfabeticos y decimales
no coinciden con el convertidor entero de Flask.
En estos casos, el router genera una respuesta HTML 404.

#### Orden de validacion

1. Validar el rango del identificador.
2. Consultar la existencia de la categoria.
3. Validar el tipo de contenido.
4. Interpretar el cuerpo JSON.
5. Validar los datos mediante CategoriaUpdate.
6. Comprobar nombres duplicados excluyendo el ID actual.
7. Modificar los campos editables.
8. Confirmar la transaccion.
9. Serializar el registro actualizado.

El primer error detectado determina la respuesta HTTP.

#### Implementacion tecnica

El metodo put pertenece a CategoriaDetailResource
y utiliza la ruta existente /api/categorias/<int:id>.

CategoriaUpdate reutiliza las validaciones de
CategoriaCreate e incorpora extra="forbid".

La categoria se obtiene mediante db.session.get.

Los campos nombre y descripcion se modifican sobre
el objeto existente de SQLAlchemy.

La persistencia se realiza mediante db.session.commit.

Si ocurre IntegrityError, se ejecuta db.session.rollback.

La restriccion categorias_nombre_key se identifica
para devolver el mensaje especifico de nombre duplicado.

Los demas conflictos de integridad devuelven
un mensaje generico con HTTP 409.

No se requieren cambios en los modelos,
dependencias, rutas ni migraciones.

#### Idempotencia

Repetir una solicitud PUT identica produce
el mismo estado final del recurso.

La idempotencia fue comprobada mediante tres
solicitudes consecutivas en cada escenario definido.

Esta comprobacion no implica necesariamente
la ausencia de escrituras SQL redundantes.

#### Integridad referencial

La actualizacion conserva la clave primaria
de la categoria y los valores de productos.categoria_id.

Se verifico la conservacion de los seis productos
asociados a las categorias 1 y 2.

#### Metodos HTTP disponibles

La ruta individual admite GET, PUT, DELETE, HEAD y OPTIONS.

POST y PATCH no estan habilitados
en esta ruta.

#### Alcance y limitaciones

El endpoint fue validado en el entorno de desarrollo.

Se comprobaron conflictos de integridad simulados
mediante flush y rollback reales.

Todavia no se han reproducido conflictos reales
de restricciones ni condiciones de concurrencia.

La autenticacion y autorizacion siguen pendientes.

### POST /api/categorias

Registra una nueva categoría después de validar
y normalizar los datos recibidos.

#### Campos de entrada

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| nombre | string | Sí | De 1 a 100 caracteres y único |
| descripcion | string o null | No | De 1 a 255 caracteres cuando se proporciona |

#### Reglas de validación

Nombre:

- Es obligatorio.
- Debe ser una cadena de texto.
- Debe contener entre 1 y 100 caracteres.
- No admite cadenas vacías.
- No admite cadenas compuestas únicamente por espacios.
- No admite valores numéricos ni nulos.
- No admite nombres duplicados.

Descripción:

- Es opcional.
- Puede omitirse.
- Puede recibir explícitamente el valor null.
- Cuando se proporciona como texto, debe contener
  entre 1 y 255 caracteres.
- No admite cadenas vacías.
- No admite cadenas compuestas únicamente por espacios.
- No admite valores numéricos.

#### Normalización de datos

CategoriaCreate utiliza ConfigDict con la opción
str_strip_whitespace=True.

Esta configuración elimina los espacios externos
del nombre y de la descripción antes de aplicar
las restricciones de longitud.

La normalización conserva las mayúsculas,
las minúsculas y los espacios internos.

No se aplica una conversión automática a mayúsculas
o minúsculas.

La comprobación de duplicados utiliza el nombre
resultante de la normalización.

#### Ejemplo de registro con normalización

Cuerpo de la solicitud:

```json
{
  "nombre": "  Automatizacion Industrial Validada  ",
  "descripcion": "  Equipos de control y automatizacion industrial  "
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 3,
  "nombre": "Automatizacion Industrial Validada",
  "descripcion": "Equipos de control y automatizacion industrial"
}
```

Los espacios externos fueron eliminados antes
de almacenar los datos en PostgreSQL.

#### Ejemplo con descripción omitida

Cuerpo de la solicitud:

```json
{
  "nombre": "Categoria Minima Validada"
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 4,
  "nombre": "Categoria Minima Validada",
  "descripcion": null
}
```

#### Ejemplo con descripción nula

Cuerpo de la solicitud:

```json
{
  "nombre": "Categoria Opcional Validada",
  "descripcion": null
}
```

Respuesta obtenida: HTTP 201 Created.

```json
{
  "id": 5,
  "nombre": "Categoria Opcional Validada",
  "descripcion": null
}
```

Los identificadores de estos ejemplos corresponden
a los registros creados durante las pruebas
en el entorno de desarrollo.

#### Códigos de respuesta HTTP

| Código | Significado | Condición |
|---|---|---|
| 200 | OK | Consulta realizada correctamente |
| 201 | Created | Categoría registrada correctamente |
| 400 | Bad Request | Datos que no cumplen las validaciones |
| 409 | Conflict | Nombre de categoría duplicado |
| 409 | Conflict | Error de integridad durante la persistencia |

#### Manejo de errores de validación

Los errores generados por Pydantic se capturan
mediante ValidationError.

La serialización de errores utiliza:

```python
json.loads(e.json())
```

Esto permite devolver los errores de validación
mediante una estructura compatible con JSON.

Ejemplo de solicitud inválida:

```json
{
  "nombre": "   ",
  "descripcion": ""
}
```

Respuesta esperada: HTTP 400 Bad Request.

Ejemplo simplificado de respuesta:

```json
{
  "msg": "Datos inválidos",
  "errores": [
    {
      "type": "string_too_short",
      "loc": ["nombre"],
      "msg": "String should have at least 1 character"
    },
    {
      "type": "string_too_short",
      "loc": ["descripcion"],
      "msg": "String should have at least 1 character"
    }
  ]
}
```

La respuesta completa puede incluir información
adicional generada por Pydantic, como input, ctx y url.

#### Control de categorías duplicadas

Antes de registrar una categoría, CategoriaResource
consulta si existe un registro con el mismo nombre
normalizado.

Cuando se encuentra una coincidencia, devuelve
HTTP 409 Conflict.

```json
{
  "msg": "La categoría ya existe"
}
```

Se verificó el rechazo de:

- Nombres duplicados de categorías originales.
- Nombres duplicados de categorías nuevas.
- Nombres duplicados con espacios externos.

El modelo SQLAlchemy también establece una
restricción de unicidad sobre el campo nombre.

#### Manejo de errores de integridad

Las operaciones de inserción y confirmación
se ejecutan dentro de un bloque try-except.

```python
try:
    db.session.add(categoria)
    db.session.commit()
except IntegrityError:
    db.session.rollback()

    return {
        "msg": "Conflicto de integridad en la base de datos"
    }, 409
```

Cuando se captura IntegrityError, se ejecuta
rollback para revertir la sesión y se devuelve
HTTP 409 Conflict.

Ejemplo de respuesta:

```json
{
  "msg": "Conflicto de integridad en la base de datos"
}
```

El mensaje es genérico y no identifica una
restricción específica de PostgreSQL.

#### Orden de procesamiento

El registro de categorías sigue este orden:

1. Recepción de los datos JSON.
2. Validación y normalización mediante Pydantic.
3. Comprobación de nombres duplicados.
4. Creación del objeto SQLAlchemy.
5. Inserción y confirmación de la transacción.
6. Manejo de IntegrityError y rollback cuando corresponde.
7. Serialización de la respuesta.

Los datos inválidos se rechazan antes de ejecutar
la comprobación de duplicados.

Por ejemplo, una solicitud con un nombre existente
y una descripción vacía devuelve HTTP 400,
en lugar de HTTP 409.

#### Serialización de respuestas

CategoriaResponse conserva los siguientes campos:

- id: entero.
- nombre: cadena de texto.
- descripcion: cadena de texto o null.

La serialización de objetos SQLAlchemy utiliza:

```python
CategoriaResponse.model_validate(
    categoria,
    from_attributes=True
).model_dump(mode="json")
```

Este mecanismo se utiliza tanto en las consultas GET
como en las respuestas de registros POST exitosos.

No se modificaron las restricciones de CategoriaResponse.

### Pruebas de fortalecimiento de categorías

Se ejecutaron 48 casos de prueba durante
el fortalecimiento del módulo.

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Pydantic | 24 | 24 | 0 |
| HTTP | 16 | 16 | 0 |
| Regresión | 8 | 8 | 0 |
| Total | 48 | 48 | 0 |

Porcentaje de éxito: 100 %.

#### Pruebas directas de Pydantic

| Grupo | Ejecutadas | Superadas |
|---|---:|---:|
| Validación del nombre | 10 | 10 |
| Validación de la descripción | 10 | 10 |
| Validaciones generales | 4 | 4 |
| Total | 24 | 24 |

Se verificaron los siguientes comportamientos:

- Obligatoriedad del nombre.
- Restricciones de longitud mínima y máxima.
- Rechazo de cadenas vacías.
- Rechazo de cadenas compuestas por espacios.
- Rechazo de tipos de datos inválidos.
- Aceptación de descripciones omitidas y nulas.
- Normalización de espacios externos.
- Conservación de mayúsculas y minúsculas.
- Validación simultánea de campos inválidos.
- Longitudes máximas después de la normalización.

#### Pruebas HTTP

| Grupo | Ejecutadas | Superadas |
|---|---:|---:|
| Consulta inicial | 1 | 1 |
| Solicitudes inválidas | 10 | 10 |
| Registros válidos | 4 | 4 |
| Consulta final | 1 | 1 |
| Total | 16 | 16 |

Las diez solicitudes inválidas devolvieron HTTP 400.

Los cuatro registros válidos devolvieron HTTP 201.

Las consultas inicial y final devolvieron HTTP 200.

Se verificó el almacenamiento de un nombre
de 100 caracteres y una descripción de 255 caracteres.

#### Pruebas de regresión

| Prueba | Caso | Resultado HTTP |
|---|---|---:|
| R1 | Duplicado de categoría original | 409 |
| R2 | Duplicado de categoría nueva | 409 |
| R3 | Duplicado con espacios externos | 409 |
| R4 | Duplicado con descripción inválida | 400 |
| R5 | Objeto JSON vacío | 400 |
| R6 | IntegrityError y rollback simulados | 409 |
| R7 | Consulta posterior al error simulado | 200 |
| R8 | Consulta HTTP final independiente | 200 |

Las ocho pruebas de regresión fueron superadas.

#### Simulación controlada de IntegrityError

La prueba R6 utilizó unittest.mock para sustituir
temporalmente db.session.commit por una excepción
IntegrityError simulada.

Se verificaron las siguientes condiciones:

- Respuesta HTTP 409.
- Mensaje genérico de conflicto de integridad.
- Una llamada al método commit simulado.
- Una llamada al método rollback real.

La prueba R7 realizó una consulta posterior
mediante Flask test_client.

Se verificaron las siguientes condiciones:

- Respuesta HTTP 200.
- Ausencia del registro utilizado en la simulación.
- Igualdad entre los registros iniciales y finales.
- Conservación de las seis categorías existentes.

La prueba R8 realizó una consulta HTTP independiente
mediante cURL y confirmó la conservación
de los registros existentes.

#### Estado final de los registros

| ID | Nombre | Estado |
|---:|---|---|
| 1 | Sensores | Registro original |
| 2 | Actuadores | Registro original |
| 3 | Automatizacion Industrial Validada | Registro de prueba |
| 4 | Categoria Minima Validada | Registro de prueba |
| 5 | Categoria Opcional Validada | Registro de prueba |
| 6 | Categoria Limite (nombre de 100 caracteres) | Registro de prueba |

Los dos registros originales se conservaron.

Los cuatro registros válidos de prueba permanecieron
almacenados en la base de datos de desarrollo.

No se observaron inserciones inesperadas como
resultado de las solicitudes inválidas, duplicadas
o de la simulación de IntegrityError.

### Consideraciones y limitaciones

- No se modificó el modelo SQLAlchemy de categorías.
- No se incorporaron dependencias adicionales.
- No se generaron migraciones de base de datos.
- No se normalizaron los registros históricos.
- Las descripciones vacías ahora se rechazan.
- Cuando no exista descripción, debe omitirse
  el campo o utilizarse el valor null.
- La normalización conserva mayúsculas y minúsculas.
- No se verificó la unicidad entre nombres que
  difieren únicamente en mayúsculas y minúsculas.
- La prueba de IntegrityError utilizó una excepción
  simulada y no una violación real de PostgreSQL.
- Las pruebas reales de concurrencia siguen pendientes.
- Los registros de prueba requieren una limpieza
  controlada posterior.
- Las pruebas todavía no forman parte de una
  suite permanente de pruebas automatizadas.
- El porcentaje de éxito corresponde únicamente
  a los casos ejecutados y no representa una
  cobertura completa del código.

### Pruebas de consulta individual de categorías

Durante la ampliación CRUD del módulo se ejecutaron
27 casos de prueba.

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| HTTP | 15 | 15 | 0 |
| Regresión | 12 | 12 | 0 |
| Total | 27 | 27 | 0 |

Porcentaje de éxito: 100 %.

#### Pruebas HTTP

| Grupo | Descripción | Ejecutadas | Superadas |
|---|---|---:|---:|
| A | Categorías existentes | 6 | 6 |
| B | Categorías inexistentes | 2 | 2 |
| C | Identificadores fuera del rango | 3 | 3 |
| D | Formatos del identificador | 4 | 4 |
| Total | | 15 | 15 |

Distribución de respuestas obtenidas:

| Código HTTP | Cantidad |
|---|---:|
| 200 | 7 |
| 400 | 3 |
| 404 | 5 |
| 500 | 0 |
| Total | 15 |

Las respuestas HTTP 400 y 404 fueron esperadas
y correspondieron a pruebas satisfactorias.

#### Pruebas de regresión

| Prueba | Caso | Resultado |
|---|---|---|
| R1 | Listado general de categorías | HTTP 200 |
| R2 | Registro de categoría duplicada | HTTP 409 |
| R3 | Registro de categoría inválida | HTTP 400 |
| R4 | Listado de proveedores | HTTP 200 |
| R5 | Listado de productos | HTTP 200 |
| R6 | Listado de usuarios | HTTP 200 |
| R7 | Identificador cero sin llamada a session.get | HTTP 400 |
| R8 | Identificador superior al límite sin llamada a session.get | HTTP 400 |
| R9 | Identificador extremadamente grande sin llamada a session.get | HTTP 400 |
| R10 | Integridad exacta de datos límite | HTTP 200 |
| R11 | Método POST no permitido | HTTP 405 |
| R12 | Consistencia entre listado y consultas individuales | HTTP 200 |

Las doce pruebas de regresión fueron superadas.

#### Protección del método de consulta

Las pruebas R7, R8 y R9 utilizaron unittest.mock
para sustituir temporalmente db.session.get.

Se verificó que los tres identificadores inválidos
devolvieran HTTP 400 sin invocar el método simulado.

La comprobación utilizó:

    consulta_mock.assert_not_called()

Las tres pruebas registraron cero llamadas
al método de consulta.

Esta verificación no constituye una auditoría
completa de todas las operaciones SQL.

#### Integridad y consistencia de los registros

La prueba R10 verificó el contenido exacto
de la categoría con identificador 6.

Resultados obtenidos:

- Longitud del nombre: 100 caracteres.
- Longitud de la descripción: 255 caracteres.
- Contenido del nombre: correcto.
- Contenido de la descripción: correcto.
- Sin truncamiento observado.

La prueba R11 verificó que una solicitud POST
al endpoint individual devolviera HTTP 405.

La cabecera Allow incluyó OPTIONS, GET y HEAD.

La prueba R12 comparó los seis objetos JSON
del listado general con sus consultas individuales.

- Registros comparados: 6.
- Coincidencias exactas: 6.
- Diferencias: 0.

R12 se contabiliza como un único caso de regresión,
aunque internamente realiza siete solicitudes.

#### Conservación de funcionalidades existentes

Las pruebas de regresión confirmaron la conservación
de las siguientes cantidades de registros:

| Módulo | Registros recuperados |
|---|---:|
| Categorías | 6 |
| Proveedores | 5 |
| Productos | 6 |
| Usuarios | 4 |
| Total | 21 |

Se verificó el funcionamiento de los listados generales,
el rechazo de categorías duplicadas y la validación
de nombres compuestos únicamente por espacios.

No se crearon nuevos registros durante esta etapa.

#### Consideraciones de la ampliación CRUD

- No se modificaron los modelos SQLAlchemy.
- No se modificaron los schemas de Pydantic.
- No se incorporaron dependencias adicionales.
- No se generaron migraciones de base de datos.
- Se conservaron las operaciones GET y POST de colección.
- Se mantuvo el comportamiento predeterminado de Flask
  para formatos de ruta incompatibles.
- No se incorporaron manejadores globales de errores.
- No se repitió una creación POST exitosa en esta etapa.
- Las pruebas todavía no forman parte de una suite
  permanente de pruebas automatizadas.
- Los resultados no representan una cobertura completa
  del código.

### Pruebas de actualizacion de categorias mediante PUT

Se realizaron pruebas de validacion, solicitudes HTTP
y comprobaciones de regresion e integridad para verificar
el funcionamiento de PUT /api/categorias/{id}.

#### Resumen de resultados

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Validaciones Pydantic | 30 | 30 | 0 |
| Pruebas HTTP | 40 | 40 | 0 |
| Regresion e integridad | 20 | 20 | 0 |
| Total | 90 | 90 | 0 |

- Pruebas ejecutadas: 90.
- Pruebas superadas: 90.
- Pruebas fallidas: 0.
- Porcentaje de exito: 100 %.

#### Validaciones directas de Pydantic

Se ejecutaron 30 casos sobre CategoriaUpdate
y su compatibilidad con los schemas existentes.

| Grupo | Descripcion | Superadas |
|---|---|---:|
| A | Datos validos y normalizacion | 8/8 |
| B | Validaciones del nombre | 7/7 |
| C | Validaciones de la descripcion | 5/5 |
| D | Campos adicionales prohibidos | 5/5 |
| E | Tipos de entrada invalidos | 3/3 |
| F | Compatibilidad con schemas existentes | 2/2 |
| Total | | 30/30 |

Se verificaron los siguientes comportamientos:

- Nombre obligatorio y no nulo.
- Longitud del nombre entre 1 y 100 caracteres.
- Descripcion opcional o null.
- Longitud de la descripcion entre 1 y 255 caracteres.
- Eliminacion de espacios exteriores.
- Conservacion de mayusculas y minusculas.
- Rechazo de cadenas vacias.
- Rechazo de tipos de datos incorrectos.
- Rechazo de campos adicionales.
- Proteccion del identificador.
- Conservacion del comportamiento de CategoriaCreate.
- Conservacion de la estructura de CategoriaResponse.

Los dos casos de compatibilidad con schemas existentes
se contabilizan dentro de las 30 pruebas directas
de Pydantic y no se duplican en el balance de regresion.

#### Pruebas HTTP

Se ejecutaron 40 casos funcionales de actualizacion.

| Grupos | Descripcion | Superadas |
|---|---|---:|
| A-B | Actualizaciones exitosas y campos opcionales | 9/9 |
| C-E | Validaciones, identificadores y conflictos | 22/22 |
| F-G | Pruebas HTTP complementarias | 9/9 |
| Total | | 40/40 |

Las comprobaciones incluyeron:

- Actualizacion completa de una categoria.
- Conservacion del nombre propio.
- Normalizacion del nombre y la descripcion.
- Longitudes minimas y maximas.
- Descripcion omitida y null explicito.
- Asignacion de una descripcion a un registro sin ella.
- Rechazo de datos invalidos.
- Rechazo de campos adicionales.
- Identificadores fuera de rango.
- Categorias inexistentes.
- Nombres duplicados.
- Validacion del protocolo HTTP y del cuerpo JSON.
- Idempotencia de las actualizaciones.
- Persistencia de los cambios en PostgreSQL.
- Restauracion de los registros modificados.

Se verificaron respuestas HTTP 200, 400, 404, 409 y 415
de acuerdo con los escenarios definidos.

Las actualizaciones exitosas fueron comprobadas
mediante consultas posteriores y verificaciones
independientes de persistencia.

#### Pruebas de regresion e integridad

| Bloque | Descripcion | Superadas |
|---|---|---:|
| R-A | Regresion de endpoints | 6/6 |
| R-B | Precedencia y protocolo | 6/6 |
| R-C | IntegrityError y rollback | 4/4 |
| R-D | Integridad referencial | 4/4 |
| Total | | 20/20 |

##### Bloque R-A: regresion de endpoints

Se verifico la continuidad del funcionamiento
de los endpoints existentes.

Resultado: 6 de 6 pruebas superadas.

##### Bloque R-B: precedencia y protocolo

Se verifico el comportamiento de las validaciones
segun el orden definido en el contrato HTTP.

Distribucion de respuestas:

| Codigo HTTP | Cantidad |
|---|---:|
| 200 | 1 |
| 400 | 3 |
| 404 | 2 |
| Total | 6 |

Resultado: 6 de 6 pruebas superadas.

##### Bloque R-C: IntegrityError y rollback

| Caso | Verificacion | Resultado |
|---|---|---|
| R13 | Restriccion categorias_nombre_key | Superada |
| R14 | Conflicto de integridad generico | Superada |
| R15 | Error sin diagnostico | Superada |
| R16 | Recuperacion funcional | Superada |

Resultados:

- Conflictos de integridad simulados: 3.
- Rollbacks reales verificados: 3.
- Recuperaciones funcionales: 1.
- Categorias conservadas: 6.
- Diferencias finales: 0.

Los conflictos fueron simulados de forma controlada.

Las operaciones de flush y rollback fueron reales.

Estas comprobaciones no sustituyen las pruebas
de conflictos reales de restricciones de PostgreSQL
ni las pruebas de concurrencia.

Resultado: 4 de 4 pruebas superadas.

##### Bloque R-D: integridad referencial

| Caso | Verificacion | Resultado |
|---|---|---|
| R17 | Actualizacion de categoria 1 | Superada |
| R18 | Actualizacion de categoria 2 | Superada |
| R19 | Proteccion del identificador | Superada |
| R20 | Auditoria integral de relaciones | Superada |

Se verificaron las siguientes relaciones:

| Producto ID | Categoria ID |
|---:|---:|
| 1 | 1 |
| 3 | 2 |
| 4 | 2 |
| 5 | 1 |
| 6 | 1 |
| 7 | 2 |

Las categorias 1 y 2 fueron actualizadas temporalmente
y restauradas despues de cada comprobacion.

Se verifico que los productos conservaran
sus identificadores, claves foraneas y datos.

Tambien se comprobo el funcionamiento de la relacion
ORM mediante producto.categoria.

Resultados:

- Categorias conservadas: 6.
- Productos conservados: 6.
- Relaciones conservadas: 6.
- Diferencias en categorias: 0.
- Diferencias en productos: 0.
- Diferencias en claves foraneas: 0.

Resultado: 4 de 4 pruebas superadas.

#### Verificaciones estructurales complementarias

Se comprobaron ocho rutas API y trece operaciones HTTP.

| Metodo | Operaciones |
|---|---:|
| GET | 8 |
| POST | 4 |
| PUT | 1 |
| PATCH | 0 |
| DELETE | 0 |
| Total | 13 |

La auditoria de rutas obtuvo 12 de 12 verificaciones
correctas y las comprobaciones OPTIONS obtuvieron
5 de 5 verificaciones correctas.

Estas 17 comprobaciones estructurales y de registro
HTTP no se incluyen en las 90 pruebas funcionales.

#### Estado final de los registros

Las categorias utilizadas durante las pruebas
fueron restauradas a sus valores originales.

Se conservaron las seis categorias y los seis productos.

No se detectaron diferencias finales en los registros
ni en las relaciones verificadas.

Los respaldos temporales se conservaron fuera
del repositorio durante la ejecucion de las pruebas.

#### Alcance de las pruebas

Las pruebas corresponden al entorno de desarrollo.

Los casos que contienen varias solicitudes HTTP
se contabilizan como un unico caso definido.

Las solicitudes preliminares, comprobaciones
estructurales y operaciones de restauracion
no se contabilizan como pruebas funcionales adicionales.

No se realizaron cambios en los modelos,
dependencias, rutas ni migraciones.

Todavia se encuentran pendientes:

- Conflictos reales de integridad y concurrencia.
- Autenticacion y autorizacion.
- Actualizacion parcial mediante PATCH.
- Suite permanente de pruebas automatizadas.

Los resultados obtenidos no representan
una cobertura completa del backend.

### DELETE /api/categorias/{id}

Permite eliminar físicamente una categoría existente
mediante su identificador.

La eliminación solamente se permite cuando la categoría
no tiene productos asociados.

#### Parámetros de la ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | Integer | Sí | Identificador de la categoría |

El identificador debe encontrarse entre 1 y 2147483647,
correspondiente al rango positivo de PostgreSQL INTEGER.

La solicitud DELETE no requiere un cuerpo JSON.

#### Ejemplo de solicitud

~~~bash
curl -X DELETE http://127.0.0.1:5000/api/categorias/1
~~~

Advertencia: esta solicitud elimina físicamente el registro
si existe y no tiene productos asociados.

El identificador es ilustrativo y debe reemplazarse por
el de una categoría de prueba cuya eliminación esté autorizada.

#### Respuesta exitosa

HTTP 200 OK

~~~json
{
  "msg": "La categoría se eliminó correctamente"
}
~~~

Después de una eliminación exitosa, una consulta GET
sobre el mismo identificador devuelve HTTP 404.

Una nueva solicitud DELETE sobre el registro eliminado
también devuelve HTTP 404.

#### Identificador fuera de rango

HTTP 400 Bad Request

~~~json
{
  "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

Los identificadores negativos y no numéricos son
rechazados por el enrutamiento de Flask mediante HTTP 404.

#### Categoría inexistente

HTTP 404 Not Found

~~~json
{
  "msg": "La categoría no existe"
}
~~~

#### Categoría con productos asociados

HTTP 409 Conflict

~~~json
{
  "msg": "No se puede eliminar la categoría porque tiene productos asociados"
}
~~~

La categoría y sus productos asociados permanecen
almacenados sin modificaciones.

#### Conflicto de integridad

HTTP 409 Conflict

~~~json
{
  "msg": "Conflicto de integridad en la base de datos"
}
~~~

Si SQLAlchemy genera IntegrityError durante la eliminación
o la confirmación de la transacción, se ejecuta
db.session.rollback() para revertir la operación.

#### Códigos de respuesta

| Código HTTP | Descripción |
|---|---|
| 200 | Categoría eliminada correctamente |
| 400 | Identificador fuera del rango permitido |
| 404 | Categoría inexistente o ruta no reconocida |
| 405 | Método HTTP no permitido para la ruta |
| 409 | Productos asociados o conflicto de integridad |

La solicitud DELETE sobre /api/categorias sin identificador
devuelve HTTP 405.

Las respuestas generadas por el enrutamiento pueden
tener una estructura diferente de las respuestas del resource.

#### Protección de integridad referencial

La tabla productos contiene la clave foránea categoria_id,
que referencia el identificador de la tabla categorias.

La implementación consulta previamente los productos
asociados mediante Producto.query.filter_by(categoria_id=id).

No se utiliza eliminación en cascada.

Para eliminar una categoría con productos asociados,
primero deben eliminarse o reasignarse de forma autorizada
todos los productos que dependen de ella.

La restricción productos_categoria_id_fkey de PostgreSQL
proporciona una protección adicional de integridad referencial.

#### Implementación técnica

- Archivo: resources/categoriaResource.py.
- Clase: CategoriaDetailResource.
- Método: delete(self, id).
- Modelo principal: Categoria.
- Modelo relacionado: Producto.
- Consulta individual: db.session.get(Categoria, id).
- Eliminación: db.session.delete(categoria).
- Confirmación: db.session.commit().
- Recuperación ante IntegrityError: db.session.rollback().

No se requieren nuevos schemas de Pydantic,
dependencias, migraciones ni modificaciones del router.

La ruta individual admite GET, PUT, DELETE, HEAD y OPTIONS.

#### Resultados de validación de DELETE categorías

| Grupo de verificaciones | Aprobadas |
|---|---:|
| Auditoría estática | 10 |
| Registro del método HTTP | 10 |
| Eliminación e identificadores | 20 |
| Protección de integridad referencial | 20 |
| Recuperación transaccional simulada | 20 |
| Regresión del módulo | 30 |
| Total | 110 |

- Verificaciones funcionales: 90.
- Verificaciones complementarias: 20.
- Verificaciones fallidas: 0.
- Porcentaje de éxito: 100 %.

Las pruebas utilizaron registros temporales controlados
y comprobaron la ausencia de registros residuales
correspondientes a dichas ejecuciones.

La recuperación transaccional se verificó mediante
una excepción IntegrityError simulada después de flush().

Estos resultados no sustituyen las pruebas de concurrencia
real ni representan una cobertura completa del código.

#### Consideraciones de seguridad

La eliminación es física y no implementa borrado lógico.

Actualmente no existe autenticación ni autorización
para proteger esta operación.

El endpoint debe utilizarse únicamente en entornos
controlados hasta implementar los controles de acceso
correspondientes.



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

### GET /api/proveedores/{id}

Permite consultar un proveedor especifico mediante su
identificador unico.

#### Parametros de ruta

| Parametro | Tipo | Obligatorio | Descripcion |
|---|---|---|---|
| id | Integer | Si | Identificador unico del proveedor |

El identificador debe encontrarse entre 1 y 2147483647.

No requiere cuerpo JSON en la solicitud.

#### Ejemplo de solicitud

~~~http
GET /api/proveedores/1
~~~

Ejemplo utilizando curl:

~~~bash
curl -i http://127.0.0.1:5000/api/proveedores/1
~~~

#### Respuesta exitosa

Codigo HTTP: **200 OK**

~~~json
{
    "id": 1,
    "nombre": "Electro Industrial",
    "ruc": "20123456789",
    "telefono": "987654321",
    "email": "ventas@example.com",
    "direccion": "Arequipa, Peru"
}
~~~

La respuesta contiene un objeto JSON individual,
no una lista de proveedores.

Los campos opcionales telefono, email y direccion
pueden contener valores nulos.

El RUC se devuelve como una cadena de texto.

#### Respuestas HTTP

| Codigo | Descripcion |
|---|---|
| 200 OK | Proveedor encontrado correctamente |
| 400 Bad Request | Identificador fuera del rango permitido |
| 404 Not Found | Proveedor inexistente o ruta incompatible |
| 405 Method Not Allowed | Metodo HTTP no permitido |

#### Proveedor inexistente

Si el identificador es valido pero no corresponde
a un proveedor registrado, se devuelve HTTP 404.

~~~json
{
    "msg": "El proveedor no existe"
}
~~~

Ejemplo:

~~~bash
curl -i http://127.0.0.1:5000/api/proveedores/999999
~~~

#### Identificador fuera del rango permitido

Si el identificador es cero o supera el valor
2147483647, se devuelve HTTP 400.

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

Ejemplo:

~~~bash
curl -i http://127.0.0.1:5000/api/proveedores/2147483648
~~~

#### Comportamiento de los identificadores

| Identificador | HTTP | Comportamiento |
|---|---|---|
| 1 | 200 | Proveedor existente |
| 2 | 200 | Proveedor existente |
| 5 | 200 | Proveedor con datos normalizados |
| 6 | 200 | Proveedor con campos opcionales omitidos |
| 7 | 200 | Proveedor con campos opcionales nulos |
| 999999 | 404 | Proveedor inexistente |
| 2147483647 | 404 | Limite permitido sin registro asociado |
| 0 | 400 | Identificador inferior al minimo |
| 2147483648 | 400 | Identificador superior al maximo |
| 99999999999999999999 | 400 | Identificador fuera del rango |
| -1 | 404 | Formato rechazado por Flask |
| abc | 404 | Formato rechazado por Flask |
| 1.5 | 404 | Formato rechazado por Flask |
| 001 | 200 | Convertido al identificador entero 1 |

Los identificadores negativos, alfabeticos y decimales
son rechazados durante el enrutamiento de Flask.

Actualmente, estos errores de enrutamiento pueden
devolver una respuesta HTML en lugar de JSON.

#### Detalles tecnicos de implementacion

- Resource: `ProveedorDetailResource`.
- Modelo SQLAlchemy: `Proveedor`.
- Schema de respuesta: `ProveedorResponse`.
- Ruta Flask: `/api/proveedores/<int:id>`.
- Consulta por clave primaria: `db.session.get(Proveedor, id)`.
- Validacion previa del rango del identificador.
- Limite superior compatible con INTEGER de PostgreSQL.
- Serializacion mediante `model_validate()` con
  `from_attributes=True`.
- Conversion de respuesta mediante `model_dump(mode="json")`.
- Conservacion de los campos opcionales nulos.
- Conservacion de los datos previamente normalizados.
- Operacion de solo lectura.
- Consistencia entre listado general y consulta individual.

La validacion del rango se realiza antes de invocar
el metodo `db.session.get()`.

#### Metodos HTTP permitidos

La ruta individual admite GET, PUT, DELETE y los metodos HEAD
y OPTIONS proporcionados por Flask.

Una solicitud POST dirigida a esta ruta devuelve
HTTP 405 Method Not Allowed.

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

La actualizacion mediante PUT y la eliminacion mediante DELETE
ya se encuentran implementadas.
La actualizacion parcial mediante PATCH permanece pendiente.

### PUT /api/proveedores/{id}

Actualiza completamente los datos de un proveedor existente
mediante su identificador.

La operacion conserva el identificador original del proveedor
y las relaciones existentes con los productos.

No permite crear proveedores mediante PUT cuando el ID
solicitado no existe.

#### Parametros de ruta

| Parametro | Tipo | Obligatorio | Restriccion |
|---|---|---|---|
| id | Integer | Si | Entre 1 y 2147483647 |

El identificador debe encontrarse dentro del rango positivo
permitido por PostgreSQL para el tipo INTEGER.

#### Encabezados HTTP

~~~http
Content-Type: application/json
~~~

Flask tambien reconoce los tipos de contenido
application/*+json como JSON.

#### Validacion de campos

El cuerpo de la solicitud se valida mediante ProveedorUpdate.

Este schema hereda las restricciones de ProveedorCreate
y prohibe los campos adicionales.

| Campo | Tipo | Obligatorio | Restricciones |
|---|---|---|---|
| nombre | String | Si | Entre 1 y 150 caracteres |
| ruc | String | Si | Exactamente 11 digitos ASCII |
| telefono | String o null | No | Entre 1 y 20 caracteres |
| email | EmailStr o null | No | Email valido, maximo 120 caracteres |
| direccion | String o null | No | Entre 1 y 255 caracteres |

El RUC debe enviarse como una cadena de texto.

Los campos obligatorios no admiten valores null.

Los campos opcionales admiten valores null.

Los campos adicionales, incluido id, son rechazados.

#### Normalizacion de datos

ProveedorUpdate utiliza la configuracion:

~~~python
{
    "str_strip_whitespace": True,
    "extra": "forbid"
}
~~~

Se eliminan los espacios iniciales y finales de los
campos de texto durante la validacion.

Las cadenas vacias o compuestas exclusivamente por espacios
no son validas para los campos de texto definidos.

El email se valida mediante EmailStr de Pydantic.

#### Semantica de reemplazo completo

PUT realiza el reemplazo completo de los campos editables
del proveedor.

Los campos nombre y ruc deben estar presentes en cada
solicitud de actualizacion.

Los campos telefono, email y direccion que se omitan
adquieren el valor null.

Enviar explicitamente null en un campo opcional
tambien elimina su valor anterior.

La actualizacion parcial mediante PATCH no se encuentra
implementada.

#### Ejemplo de solicitud completa

~~~http
PUT /api/proveedores/1
Content-Type: application/json
~~~

~~~json
{
    "nombre": "Electro Industrial Actualizado",
    "ruc": "20123456789",
    "telefono": "987654321",
    "email": "ventas@example.com",
    "direccion": "Arequipa, Peru"
}
~~~

#### Respuesta exitosa

Codigo HTTP: 200 OK.

~~~json
{
    "id": 1,
    "nombre": "Electro Industrial Actualizado",
    "ruc": "20123456789",
    "telefono": "987654321",
    "email": "ventas@example.com",
    "direccion": "Arequipa, Peru"
}
~~~

La respuesta contiene el proveedor actualizado,
incluyendo su identificador original.

#### Ejemplo de solicitud minima

~~~json
{
    "nombre": "Electro Industrial",
    "ruc": "20123456789"
}
~~~

Respuesta HTTP 200:

~~~json
{
    "id": 1,
    "nombre": "Electro Industrial",
    "ruc": "20123456789",
    "telefono": null,
    "email": null,
    "direccion": null
}
~~~

Este ejemplo demuestra que los campos opcionales omitidos
no conservan automaticamente sus valores anteriores.

#### Respuestas HTTP

| Codigo | Significado |
|---|---|
| 200 | Proveedor actualizado correctamente |
| 400 | ID fuera de rango, JSON invalido o datos invalidos |
| 404 | Proveedor inexistente o ruta no reconocida |
| 409 | RUC duplicado o conflicto de integridad |
| 415 | Tipo de contenido no compatible con JSON |

#### Identificador fuera del rango permitido

Una solicitud con ID igual a cero o superior a
2147483647 devuelve HTTP 400.

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

Los identificadores negativos, decimales o no numericos
no coinciden con el convertidor entero de la ruta
y generan HTTP 404 desde Flask.

Estos errores de enrutamiento pueden presentar
una respuesta HTML en lugar de JSON.

#### Proveedor inexistente

Si el identificador es valido pero no corresponde
a un proveedor registrado, se devuelve HTTP 404.

~~~json
{
    "msg": "El proveedor no existe"
}
~~~

No se crea un nuevo proveedor como consecuencia
de esta solicitud.

#### Tipo de contenido incorrecto

Si la solicitud no utiliza un tipo de contenido
compatible con JSON, se devuelve HTTP 415.

~~~json
{
    "msg": "El Content-Type debe ser application/json"
}
~~~

#### JSON mal formado

Si el cuerpo JSON no puede interpretarse,
se devuelve HTTP 400.

~~~json
{
    "msg": "JSON inválido"
}
~~~

#### Datos invalidos

Si el cuerpo no cumple las restricciones de
ProveedorUpdate, se devuelve HTTP 400.

La respuesta contiene:

- msg: Datos inválidos.
- errores: lista de errores generada por Pydantic.

Los errores se serializan mediante json.loads(e.json()).

Esto permite devolver detalles de validacion
compatibles con JSON.

#### Control de RUC duplicado

El RUC debe permanecer unico entre los proveedores.

El proveedor puede conservar su propio RUC durante
una actualizacion.

La consulta de duplicados excluye el identificador
del proveedor que se esta actualizando.

~~~python
duplicado = Proveedor.query.filter(
    Proveedor.ruc == data.ruc,
    Proveedor.id != id
).first()
~~~

Si el RUC pertenece a otro proveedor,
se devuelve HTTP 409.

~~~json
{
    "msg": "El RUC del proveedor ya existe"
}
~~~

La validacion previa complementa la restriccion
de unicidad existente en PostgreSQL.

#### Manejo de conflictos de integridad

La actualizacion se confirma mediante db.session.commit().

Si se produce una excepcion IntegrityError,
se ejecuta db.session.rollback().

Cuando la restriccion identificada es
proveedores_ruc_key, se devuelve HTTP 409
con el mensaje de RUC duplicado.

Para otros conflictos de integridad,
se devuelve HTTP 409.

~~~json
{
    "msg": "Conflicto de integridad en la base de datos"
}
~~~

El rollback permite revertir los cambios de la
transaccion fallida.

#### Orden de validacion y procesamiento

1. Validar el rango del identificador.
2. Consultar el proveedor mediante db.session.get().
3. Verificar que el proveedor existe.
4. Interpretar el cuerpo JSON de la solicitud.
5. Validar los datos mediante ProveedorUpdate.
6. Verificar que el RUC no pertenece a otro proveedor.
7. Asignar los cinco campos editables.
8. Confirmar la transaccion.
9. Gestionar posibles errores de integridad.
10. Serializar el proveedor actualizado.

La validacion del identificador y la existencia del
proveedor tienen prioridad sobre la validacion del cuerpo.

#### Serializacion de la respuesta

La respuesta utiliza ProveedorResponse.

~~~python
ProveedorResponse.model_validate(
    proveedor,
    from_attributes=True
).model_dump(mode="json")
~~~

La respuesta exitosa devuelve HTTP 200.

#### Integridad referencial

La actualizacion modifica exclusivamente los campos:

- nombre.
- ruc.
- telefono.
- email.
- direccion.

No modifica el identificador primario del proveedor.

La clave foranea productos.proveedor_id conserva
su referencia al proveedor original.

La implementacion no requiere modificaciones del modelo
ni migraciones de base de datos.

#### Idempotencia

Repetir una solicitud PUT valida con los mismos datos
produce el mismo estado final del proveedor, siempre que
no existan cambios externos entre las solicitudes.

No se crean proveedores adicionales al repetir PUT.

#### Metodos HTTP permitidos

La ruta individual /api/proveedores/{id} admite:

- GET.
- PUT.
- HEAD.
- OPTIONS.

La ruta de coleccion /api/proveedores conserva
GET, POST, HEAD y OPTIONS.

DELETE ya se encuentra implementado.
PATCH permanece pendiente.

#### Limitaciones y consideraciones

- El RUC se valida por su formato y unicidad.
- No se verifica el digito de control del RUC.
- No se consulta la existencia del RUC en SUNAT.
- El telefono no se valida contra un formato internacional.
- La validacion del email no garantiza que exista el buzon.
- No se implementa actualizacion parcial mediante PATCH.
- No se implementa creacion mediante PUT.
- No se implementa control de versiones para actualizaciones
  concurrentes.
- Las pruebas de conflictos concurrentes reales permanecen
  pendientes.

---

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


### Pruebas de consulta individual de proveedores

Durante la implementacion del endpoint individual
de proveedores se ejecutaron 26 pruebas funcionales
y de regresion en el entorno de desarrollo.

#### Resumen de resultados

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Pruebas HTTP | 14 | 14 | 0 |
| Pruebas de regresion | 12 | 12 | 0 |
| Total | 26 | 26 | 0 |

Porcentaje de pruebas superadas: **100 %**.

#### Pruebas HTTP

| Grupo | Descripcion | Superadas |
|---|---|---:|
| A | Proveedores existentes | 5/5 |
| B | Proveedores inexistentes | 2/2 |
| C | Identificadores fuera del rango | 3/3 |
| D | Formatos y conversion del identificador | 4/4 |
| Total | | 14/14 |

##### Grupo A - Proveedores existentes

| Prueba | Identificador | HTTP esperado | HTTP obtenido |
|---|---:|---:|---:|
| 1 | 1 | 200 | 200 |
| 2 | 2 | 200 | 200 |
| 3 | 5 | 200 | 200 |
| 4 | 6 | 200 | 200 |
| 5 | 7 | 200 | 200 |

Se verifico la recuperacion de los cinco proveedores
existentes y la conservacion de sus datos.

##### Grupo B - Proveedores inexistentes

| Prueba | Identificador | HTTP esperado | HTTP obtenido |
|---|---:|---:|---:|
| 6 | 999999 | 404 | 404 |
| 7 | 2147483647 | 404 | 404 |

Ambas respuestas contienen el mensaje:

~~~json
{
    "msg": "El proveedor no existe"
}
~~~

##### Grupo C - Identificadores fuera del rango

| Prueba | Identificador | HTTP esperado | HTTP obtenido |
|---|---:|---:|---:|
| 8 | 0 | 400 | 400 |
| 9 | 2147483648 | 400 | 400 |
| 10 | 99999999999999999999 | 400 | 400 |

Las tres respuestas contienen el mensaje:

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

##### Grupo D - Formatos y conversion

| Prueba | Identificador | HTTP esperado | HTTP obtenido |
|---|---|---:|---:|
| 11 | -1 | 404 | 404 |
| 12 | abc | 404 | 404 |
| 13 | 1.5 | 404 | 404 |
| 14 | 001 | 200 | 200 |

Los tres formatos incompatibles fueron rechazados
durante el enrutamiento de Flask mediante respuestas
HTML con codigo HTTP 404.

El identificador 001 fue convertido al entero 1
y devolvio los datos de Electro Industrial.

#### Distribucion de respuestas HTTP

| Codigo HTTP | Cantidad |
|---|---:|
| 200 OK | 6 |
| 400 Bad Request | 3 |
| 404 Not Found | 5 |
| 500 Internal Server Error | 0 |
| Total | 14 |

Las respuestas 400 y 404 corresponden a resultados
esperados de las pruebas negativas.

#### Pruebas de regresion

| Grupo | Descripcion | Superadas |
|---|---|---:|
| R-A | Conservacion de funcionalidades existentes | 6/6 |
| R-B | Proteccion del metodo de consulta | 3/3 |
| R-C | Serializacion, metodos HTTP y consistencia | 3/3 |
| Total | | 12/12 |

##### Grupo R-A - Funcionalidades existentes

| Prueba | Descripcion | HTTP obtenido | Resultado |
|---|---|---:|---|
| R1 | Listado general de proveedores | 200 | Superada |
| R2 | Registro con RUC duplicado | 409 | Superada |
| R3 | Registro con nombre invalido | 400 | Superada |
| R4 | Listado general de categorias | 200 | Superada |
| R5 | Listado general de productos | 200 | Superada |
| R6 | Listado general de usuarios | 200 | Superada |

La proteccion contra RUC duplicados y la validacion
de nombres vacios continuaron funcionando.

Los listados generales recuperaron los registros
esperados de cada modulo.

##### Grupo R-B - Proteccion del metodo de consulta

Se utilizo `app.test_client()` junto con
`unittest.mock.patch.object()` para sustituir
temporalmente el metodo `db.session.get()`.

| Prueba | Identificador | HTTP obtenido | Llamadas a get |
|---|---:|---:|---:|
| R7 | 0 | 400 | 0 |
| R8 | 2147483648 | 400 | 0 |
| R9 | 99999999999999999999 | 400 | 0 |

En los tres casos se verificaron:

- Codigo HTTP 400.
- Respuesta en formato JSON.
- Mensaje exacto de identificador fuera del rango.
- Ausencia de llamadas a `db.session.get()`.

Se utilizo `assert_not_called()` para confirmar
que el metodo protegido no fue invocado.

El metodo original se restaura al finalizar
cada contexto de simulacion.

Estas pruebas verifican especificamente la ausencia
de llamadas a `db.session.get()`, no la ausencia
absoluta de cualquier operacion SQL.

##### Grupo R-C - Serializacion y consistencia

| Prueba | Descripcion | Resultado |
|---|---|---|
| R10 | Serializacion de campos normalizados y opcionales | Superada |
| R11 | Rechazo de POST en la ruta individual | Superada |
| R12 | Consistencia entre listado y detalle | Superada |

###### R10 - Serializacion

Se verificaron los proveedores con ID 5, 6 y 7.

| Caracteristica | Resultado |
|---|---|
| Proveedores verificados | 3/3 |
| Respuestas HTTP | 200 OK |
| Campos por proveedor | 6 |
| Tipo del identificador | Integer |
| Tipo del RUC | String |
| Longitud del RUC | 11 caracteres |
| Datos normalizados | Conservados |
| Campos opcionales nulos | Conservados |
| Contenido JSON exacto | Correcto |

###### R11 - Metodo POST no permitido

Se ejecuto una solicitud POST sobre la ruta
individual `/api/proveedores/1`.

Resultado obtenido:

~~~text
HTTP/1.1 405 METHOD NOT ALLOWED
Content-Type: application/json
Allow: OPTIONS, GET, HEAD
~~~

Respuesta:

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

Se confirmo que la ruta individual rechaza POST.

###### R12 - Consistencia entre listado y detalle

Se recupero el listado general de proveedores
y se comparo cada objeto JSON con su respuesta
individual correspondiente.

| Identificador | Proveedor | Resultado |
|---|---|---|
| 1 | Electro Industrial | Identico |
| 2 | Automatizacion Industrial | Identico |
| 5 | Proveedor Validado SAC | Identico |
| 6 | Proveedor Minimo SAC | Identico |
| 7 | Proveedor Opcional SAC | Identico |

Resultados:

- Proveedores esperados: 5.
- Proveedores encontrados: 5.
- Coincidencias exactas: 5.
- Diferencias: 0.
- Nuevos registros observados: 0.

Las pruebas R10 y R12 incluyen multiples solicitudes
internas, pero cada bloque se contabiliza como
un unico caso de regresion.

#### Estado de los registros

| Modulo | Registros recuperados |
|---|---:|
| Proveedores | 5 |
| Categorias | 6 |
| Productos | 6 |
| Usuarios | 4 |
| Total | 21 |

No se observaron nuevos registros de proveedores
despues de las solicitudes POST rechazadas.

#### Alcance y limitaciones de las pruebas

- Se ejecutaron 14 pruebas HTTP y 12 de regresion.
- Las 26 pruebas planificadas fueron superadas.
- No se observaron errores HTTP 500.
- No se modificaron modelos ni schemas.
- No se incorporaron nuevas dependencias.
- No se requirieron migraciones de base de datos.
- No se volvio a ejecutar un POST exitoso de proveedores.
- Las pruebas no constituyen una suite automatizada permanente.
- Los errores de enrutamiento HTML y JSON aun no estan unificados.
- El porcentaje de pruebas superadas no representa
  el porcentaje de cobertura del codigo fuente.

### Pruebas de actualizacion de proveedores mediante PUT

Las pruebas se ejecutaron en el entorno de desarrollo
de ElectroStock API utilizando Flask, Pydantic,
SQLAlchemy y PostgreSQL.

El objetivo fue verificar el funcionamiento del endpoint:

~~~http
PUT /api/proveedores/{id}
~~~

Se evaluaron la validacion de datos, el comportamiento
HTTP, la persistencia, la integridad referencial y
la compatibilidad con las operaciones existentes.

#### Balance general de pruebas

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Validacion directa con Pydantic | 60 | 60 | 0 |
| Pruebas HTTP | 66 | 66 | 0 |
| Pruebas de regresion | 22 | 22 | 0 |
| Total | 148 | 148 | 0 |

- Pruebas ejecutadas: 148.
- Pruebas superadas: 148.
- Pruebas fallidas: 0.
- Tasa de exito: 100 %.

#### Pruebas directas de Pydantic

Se ejecutaron 60 casos de validacion directa
del schema ProveedorUpdate.

Las validaciones comprenden:

- Campos obligatorios.
- Campos opcionales.
- Valores null.
- Longitudes minimas y maximas.
- Formato del RUC.
- Validacion del email.
- Normalizacion de espacios.
- Rechazo de campos adicionales.
- Proteccion del identificador.
- Compatibilidad con las restricciones de ProveedorCreate.

Resultado: 60 de 60 pruebas superadas.

#### Pruebas HTTP

Se ejecutaron 66 casos de prueba distribuidos
en siete grupos.

| Grupo | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| A | 7 | 7 | 0 |
| B | 7 | 7 | 0 |
| C | 15 | 15 | 0 |
| D | 13 | 13 | 0 |
| E | 12 | 12 | 0 |
| F | 9 | 9 | 0 |
| G | 3 | 3 | 0 |
| Total | 66 | 66 | 0 |

Las pruebas HTTP evaluaron el comportamiento del
endpoint ante solicitudes validas e invalidas.

Se verificaron los siguientes aspectos:

- Actualizacion completa del proveedor.
- Conservacion del identificador original.
- Normalizacion de los datos recibidos.
- Conservacion del RUC propio.
- Reemplazo de los campos opcionales.
- Asignacion de null a los campos opcionales omitidos.
- Rechazo de datos invalidos.
- Rechazo de campos adicionales.
- Control de RUC duplicado.
- Identificadores fuera del rango permitido.
- Proveedores inexistentes.
- Tipos de contenido incorrectos.
- Cuerpos JSON mal formados.
- Idempotencia de las solicitudes PUT.
- Conservacion de los registros originales.

Resultado: 66 de 66 pruebas superadas.

#### Codigos HTTP evaluados

| Codigo | Comportamiento esperado |
|---|---|
| 200 | Actualizacion correcta |
| 400 | Identificador o datos invalidos |
| 404 | Proveedor inexistente o ruta no reconocida |
| 409 | RUC duplicado o conflicto de integridad |
| 415 | Tipo de contenido incompatible con JSON |

#### Pruebas de regresion

Se ejecutaron 22 casos de regresion distribuidos
en cuatro grupos.

| Grupo | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| R-A | 6 | 6 | 0 |
| R-B | 8 | 8 | 0 |
| R-C | 4 | 4 | 0 |
| R-D | 4 | 4 | 0 |
| Total | 22 | 22 | 0 |

Las pruebas de regresion permitieron verificar
la compatibilidad con las operaciones existentes,
el manejo de errores y la integridad de los datos.

Resultado: 22 de 22 pruebas superadas.

#### Compatibilidad con operaciones existentes

Se verifico que la incorporacion de PUT no
interfiere con las operaciones de consulta y
creacion previamente implementadas.

La ruta de coleccion de proveedores conserva
sus operaciones GET y POST.

La ruta individual conserva GET e incorpora PUT.

#### Manejo de errores de integridad

Se evaluo el comportamiento del endpoint ante
excepciones IntegrityError simuladas.

Se verificaron:

- Identificacion de la restriccion proveedores_ruc_key.
- Respuesta HTTP 409 para RUC duplicado.
- Respuesta HTTP 409 para conflictos genericos.
- Ejecucion de rollback.
- Conservacion de los datos originales.
- Recuperacion del funcionamiento de la API.

Estas pruebas no equivalen a una prueba de
concurrencia real entre transacciones independientes.

#### Integridad referencial

Antes de ejecutar las pruebas se genero un respaldo
de los cinco proveedores existentes y las seis
relaciones entre productos y proveedores.

Los identificadores originales de proveedores fueron:

~~~text
1, 2, 5, 6, 7
~~~

Las relaciones originales fueron:

| Producto ID | Proveedor ID |
|---:|---:|
| 1 | 1 |
| 3 | 2 |
| 4 | 5 |
| 5 | 6 |
| 6 | 7 |
| 7 | 1 |

Se verifico que las actualizaciones no modifican
la clave primaria de los proveedores ni las
referencias existentes en productos.proveedor_id.

Tambien se verifico la integridad de las relaciones
mediante el ORM de SQLAlchemy.

#### Conservacion del estado original

| Elemento | Estado inicial | Estado final |
|---|---:|---:|
| Proveedores | 5 | 5 |
| Relaciones producto-proveedor | 6 | 6 |

Los datos originales de los proveedores fueron
conservados al finalizar las pruebas.

No quedaron proveedores adicionales creados
como consecuencia de las pruebas de PUT.

Las relaciones originales permanecieron intactas.

#### Verificaciones complementarias

Adicionalmente se realizaron las siguientes auditorias:

| Auditoria | Superadas | Fallidas |
|---|---:|---:|
| Registro HTTP | 15 | 0 |
| Cierre de pruebas HTTP | 18 | 0 |
| Estado inicial de regresion | 10 | 0 |
| Cierre de regresion | 20 | 0 |
| Total | 63 | 0 |

Estas 63 verificaciones complementarias no se
suman a las 148 pruebas funcionales registradas.

Tampoco se contabilizan las comprobaciones
documentales, las consultas preliminares ni
las solicitudes auxiliares de restauracion.

#### Estado de las rutas

Al finalizar las pruebas se verificaron:

- 8 rutas API.
- 14 operaciones HTTP funcionales.
- 8 operaciones GET.
- 4 operaciones POST.
- 2 operaciones PUT.
- Ninguna operacion DELETE.
- Ninguna operacion PATCH.
- Ausencia de rutas duplicadas.

HEAD y OPTIONS no se incluyen en el conteo
de operaciones CRUD funcionales.

#### Limitaciones de las pruebas

- Los resultados corresponden al entorno de desarrollo.
- No representan una cobertura completa del backend.
- No se verifica la existencia del RUC en SUNAT.
- No se verifica el digito de control del RUC.
- No se garantiza la existencia del buzon de email.
- Las pruebas de concurrencia real permanecen pendientes.
- La autenticacion y autorizacion permanecen pendientes.
- La incorporacion de una suite permanente de pruebas
  automatizadas permanece pendiente.

#### Resultado final

La actualizacion de proveedores mediante PUT
supero las 148 pruebas funcionales definidas.

Se conservaron los datos originales y las relaciones
entre productos y proveedores.

La implementacion no requirio migraciones ni
modificaciones de los modelos de base de datos.

---

### DELETE /api/proveedores/{id}

Permite eliminar físicamente un registro de proveedores
mediante su identificador.

#### Parámetros de la ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | Integer | Sí | Identificador del registro |

El identificador debe encontrarse entre 1 y 2147483647.

La solicitud DELETE no requiere un cuerpo JSON.

#### Ejemplo de solicitud

~~~bash
curl -X DELETE http://127.0.0.1:5000/api/proveedores/1
~~~

Advertencia: la eliminación es física.
Utilizar exclusivamente identificadores de prueba
cuya eliminación esté autorizada.

#### Respuestas del resource

##### HTTP 200

~~~json
{
  "msg": "El proveedor se eliminó correctamente"
}
~~~

##### HTTP 400

~~~json
{
  "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

##### HTTP 404

~~~json
{
  "msg": "El proveedor no existe"
}
~~~

##### HTTP 409

~~~json
{
  "msg": "No se puede eliminar el proveedor porque tiene productos asociados"
}
~~~

##### HTTP 409

~~~json
{
  "msg": "Conflicto de integridad en la base de datos"
}
~~~

#### Códigos HTTP

| Código HTTP | Descripción |
|---|---|
| 200 | Registro eliminado correctamente |
| 400 | Identificador fuera del rango permitido |
| 404 | Registro inexistente o ruta no reconocida |
| 405 | Método HTTP no permitido |
| 409 | Conflicto de integridad |

Después de una eliminación exitosa, GET y DELETE
sobre el mismo identificador devuelven HTTP 404.

Los identificadores negativos y no numéricos
son rechazados por el enrutamiento mediante HTTP 404.

DELETE sobre /api/proveedores sin identificador
devuelve HTTP 405.

La ruta individual admite GET, PUT, DELETE, HEAD y OPTIONS.

Las respuestas de enrutamiento pueden tener
una estructura diferente de las del resource.

#### Integridad referencial

No se utiliza eliminación en cascada.

La eliminación de proveedores se bloquea cuando
existen productos asociados.

La consulta preventiva utiliza
Producto.query.filter_by(proveedor_id=id).

La restricción productos_proveedor_id_fkey
protege la integridad referencial en PostgreSQL.

El proveedor y sus productos permanecen almacenados
cuando la solicitud es rechazada.

Primero deben eliminarse o reasignarse de forma
autorizada todos los productos asociados.

#### Implementación técnica

- Archivo: resources/proveedorResource.py.
- Clase: ProveedorDetailResource.
- Método: delete(self, id).
- Modelo: Proveedor.
- Consulta: db.session.get(Proveedor, id).
- Eliminación: db.session.delete(proveedor).
- Confirmación: db.session.commit().
- Recuperación: db.session.rollback() ante IntegrityError.

No se requieren nuevos schemas de Pydantic,
migraciones ni modificaciones del router.

#### Resultados de validación

| Grupo de verificaciones | Aprobadas |
|---|---:|
| Auditoría estática | 10 |
| Registro HTTP | 10 |
| Eliminación e identificadores | 20 |
| Integridad referencial o aislamiento | 20 |
| Recuperación transaccional simulada | 20 |
| Regresión del módulo | 30 |
| Total | 110 |

- Verificaciones funcionales: 90.
- Verificaciones complementarias: 20.
- Verificaciones fallidas: 0.
- Porcentaje de éxito: 100 %.

Las pruebas utilizaron registros temporales controlados.
Se verificó la ausencia de residuos de dichas ejecuciones.

La recuperación transaccional se comprobó mediante
IntegrityError simulado después de flush().

Esto no sustituye las pruebas reales de concurrencia
ni representa cobertura completa del código.

#### Consideraciones de seguridad

La eliminación es física y no implementa borrado lógico.

Actualmente no existe autenticación ni autorización
para proteger esta operación.

Utilizar únicamente en entornos controlados.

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

### GET /api/productos/{id}

Permite consultar un producto individual mediante
su identificador unico.

#### Parametros de ruta

| Parametro | Tipo | Obligatorio | Descripcion |
|---|---|---|---|
| id | Integer | Si | Identificador del producto |

El identificador debe estar comprendido entre
1 y 2147483647, inclusive.

Este endpoint no requiere un cuerpo de solicitud.

#### Ejemplo de solicitud

~~~bash
curl -i http://127.0.0.1:5000/api/productos/1
~~~

#### Respuesta exitosa

Codigo HTTP: `200 OK`.

~~~json
{
    "id": 1,
    "nombre": "Contactor Schneider 25A",
    "codigo": "CONT-001",
    "descripcion": "Contactor trifasico",
    "precio": "150.50",
    "stock": 10,
    "imagen_url": null,
    "categoria_id": 1,
    "proveedor_id": 1
}
~~~

La respuesta contiene un objeto JSON individual
con los nueve campos definidos en ProductoResponse.

Consideraciones sobre los tipos de datos:

- El precio se serializa como string decimal.
- El stock se devuelve como entero.
- El identificador del producto es un entero.
- categoria_id y proveedor_id son enteros.
- descripcion e imagen_url pueden contener null.
- No se incluyen objetos anidados de categoria
  o proveedor.

#### Codigos de respuesta HTTP

| Codigo | Descripcion |
|---|---|
| 200 | Producto encontrado |
| 400 | Identificador fuera del rango permitido |
| 404 | Producto inexistente o ruta no reconocida |
| 405 | Metodo HTTP no permitido |

#### Producto inexistente

Cuando el identificador es valido, pero no existe
un producto asociado, se devuelve HTTP 404.

~~~json
{
    "msg": "El producto no existe"
}
~~~

#### Identificador fuera del rango

Cuando el identificador entero es cero o supera
2147483647, se devuelve HTTP 400.

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

#### Comportamiento de los identificadores

| Identificador | HTTP | Formato | Descripcion |
|---|---|---|---|
| 1 | 200 | JSON | Producto existente |
| 3 | 200 | JSON | Producto existente |
| 4 | 200 | JSON | Producto existente |
| 5 | 200 | JSON | Producto existente |
| 6 | 200 | JSON | Producto existente |
| 7 | 200 | JSON | Producto con valores limite |
| 999999 | 404 | JSON | Producto inexistente |
| 2147483647 | 404 | JSON | ID maximo valido sin registro |
| 0 | 400 | JSON | Inferior al minimo |
| 2147483648 | 400 | JSON | Superior al maximo |
| 99999999999999999999 | 400 | JSON | ID extremadamente grande |
| -1 | 404 | HTML | Formato rechazado por el router |
| abc | 404 | HTML | Formato rechazado por el router |
| 1.5 | 404 | HTML | Formato rechazado por el router |
| 001 | 200 | JSON | Convertido al entero 1 |

Los resultados de productos existentes e inexistentes
corresponden a los datos del entorno de desarrollo
utilizado durante las pruebas.

Los identificadores negativos, alfabeticos y decimales
son rechazados por el convertidor entero de Flask.

En estos casos, el router devuelve HTTP 404 en HTML,
sin ejecutar el resource individual.

#### Implementacion tecnica

La consulta individual utiliza los siguientes componentes:

- Resource: ProductoDetailResource.
- Modelo SQLAlchemy: Producto.
- Schema de respuesta: ProductoResponse.
- Ruta Flask: `/api/productos/<int:id>`.
- Constante de rango: MAX_POSTGRES_INTEGER.

La constante MAX_POSTGRES_INTEGER se reutiliza
desde schemas.producto y tiene el valor 2147483647.

La validacion del rango se realiza antes de ejecutar
la busqueda por clave primaria.

~~~python
producto = db.session.get(Producto, id)
~~~

Si el producto no existe, se devuelve HTTP 404.

Si existe, se utiliza ProductoResponse para
serializar la instancia del modelo SQLAlchemy.

~~~python
ProductoResponse.model_validate(
    producto, from_attributes=True
).model_dump(mode="json")
~~~

Esta serializacion conserva la precision decimal,
los valores null y los identificadores enteros.

El metodo GET es de solo lectura y no realiza
operaciones de creacion, actualizacion o eliminacion.

#### Metodos HTTP permitidos

Actualmente, la ruta individual admite:

- GET.
- PUT.
- HEAD.
- OPTIONS.

Una solicitud POST a la ruta individual devuelve
HTTP 405 METHOD NOT ALLOWED.

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

La cabecera Allow contiene GET, PUT, DELETE, HEAD y OPTIONS.
El orden de los metodos puede variar.

La actualizacion mediante PUT y la eliminacion mediante DELETE
ya se encuentran implementadas.
La actualizacion parcial mediante PATCH permanece pendiente.

### PUT /api/productos/{id}

Actualiza completamente los datos editables de un producto
existente mediante su identificador.

La operacion conserva el ID original del producto
y no crea un nuevo registro cuando el ID no existe.

#### Endpoint

~~~http
PUT /api/productos/{id}
Content-Type: application/json
~~~

#### Parametro de ruta

| Parametro | Tipo | Restriccion |
|---|---|---|
| id | integer | Entre 1 y 2147483647 |

El identificador debe encontrarse dentro del rango
positivo admitido por INTEGER de PostgreSQL.

Un ID igual a cero o superior a 2147483647
devuelve HTTP 400.

Un ID valido que no corresponde a un producto existente
devuelve HTTP 404.

Los identificadores negativos, decimales o no numericos
no coinciden con el convertidor entero de Flask
y devuelven HTTP 404 desde el enrutador.

Los identificadores con ceros iniciales pueden ser
interpretados como el entero correspondiente.

#### Cuerpo de la solicitud

El cuerpo debe contener un objeto JSON.

Se admite application/json y los tipos application/*+json
reconocidos por Flask.

| Campo | Tipo | Obligatorio | Validacion |
|---|---|---|---|
| nombre | string | Si | Entre 1 y 150 caracteres |
| codigo | string | Si | Entre 1 y 50 caracteres, unico |
| descripcion | string o null | No | Entre 1 y 500 caracteres cuando se proporciona |
| precio | Decimal | Si | Mayor o igual a cero, maximo 10 digitos y 2 decimales |
| stock | integer | Si | Entre 0 y 2147483647, entero estricto |
| imagen_url | string o null | No | URL HTTP o HTTPS, maximo 500 caracteres |
| categoria_id | integer | Si | Entre 1 y 2147483647, entero estricto |
| proveedor_id | integer | Si | Entre 1 y 2147483647, entero estricto |

#### Reglas de validacion

- Se eliminan los espacios exteriores de los campos de texto.
- Los campos de texto obligatorios no pueden quedar vacios.
- Los campos opcionales de texto no admiten cadenas vacias.
- El precio debe ser un Decimal finito y no negativo.
- El precio maximo permitido es 99999999.99.
- El precio admite valores numericos y cadenas numericas
  compatibles con las validaciones de Decimal.
- No se admiten NaN, Infinity ni -Infinity como precio.
- El stock y las claves foraneas utilizan enteros estrictos.
- No se admiten booleanos, cadenas ni valores flotantes
  para los campos enteros estrictos.
- La URL de imagen debe utilizar HTTP o HTTPS.
- La URL se normaliza mediante HttpUrl de Pydantic.
- La URL normalizada tampoco puede superar 500 caracteres.
- Los campos adicionales se rechazan mediante extra="forbid".
- El ID del producto no puede incluirse en el cuerpo.
- La categoria y el proveedor deben existir en la base de datos.

#### Actualizacion completa

PUT utiliza una semantica de reemplazo completo
de los ocho campos editables.

Los seis campos obligatorios deben estar presentes
en cada solicitud.

Los campos descripcion e imagen_url pueden omitirse
o enviarse explicitamente como null.

Cuando se omiten, su valor se reemplaza por null.
No se conserva automaticamente el valor anterior.

El campo stock es obligatorio en PUT.

Esta regla no modifica el comportamiento de POST,
donde stock conserva su valor predeterminado de cero.

No se admite actualizacion parcial mediante PATCH.

#### Ejemplo de solicitud

~~~json
{
    "nombre": "Contactor Schneider 25A actualizado",
    "codigo": "CONT-001",
    "descripcion": "Contactor trifasico industrial",
    "precio": "175.50",
    "stock": 20,
    "imagen_url": "https://example.com/contactor.jpg",
    "categoria_id": 1,
    "proveedor_id": 1
}
~~~

El ejemplo corresponde a una solicitud ilustrativa
dirigida al producto con ID 1.

No representa una modificacion permanente
de los registros utilizados durante las pruebas.

#### Respuesta exitosa - HTTP 200

~~~json
{
    "id": 1,
    "nombre": "Contactor Schneider 25A actualizado",
    "codigo": "CONT-001",
    "descripcion": "Contactor trifasico industrial",
    "precio": "175.50",
    "stock": 20,
    "imagen_url": "https://example.com/contactor.jpg",
    "categoria_id": 1,
    "proveedor_id": 1
}
~~~

La respuesta utiliza ProductoResponse.

El precio se serializa como una cadena decimal
para conservar la precision monetaria.

El identificador original permanece inalterado.

#### Respuestas HTTP

| Codigo | Significado | Motivo |
|---|---|---|
| 200 | OK | Producto actualizado correctamente |
| 400 | Bad Request | ID fuera de rango, JSON invalido o datos invalidos |
| 404 | Not Found | Producto, categoria o proveedor inexistente |
| 405 | Method Not Allowed | Metodo no registrado para la ruta solicitada |
| 409 | Conflict | Codigo duplicado o conflicto de integridad |
| 415 | Unsupported Media Type | Content-Type no admitido |

#### ID fuera de rango - HTTP 400

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

#### JSON malformado - HTTP 400

~~~json
{
    "msg": "JSON inválido"
}
~~~

#### Datos invalidos - HTTP 400

La respuesta contiene el mensaje general
y los detalles de validacion de Pydantic.

Ejemplo representativo cuando se omite stock:

~~~json
{
    "msg": "Datos inválidos",
    "errores": [
        {
            "type": "missing",
            "loc": ["stock"],
            "msg": "Field required"
        }
    ]
}
~~~

El ejemplo muestra los campos principales del error.
La respuesta real puede incluir input, url y otros
detalles generados por Pydantic.

#### Producto inexistente - HTTP 404

~~~json
{
    "msg": "El producto no existe"
}
~~~

#### Categoria inexistente - HTTP 404

~~~json
{
    "msg": "La categoría no existe"
}
~~~

#### Proveedor inexistente - HTTP 404

~~~json
{
    "msg": "El proveedor no existe"
}
~~~

#### Codigo duplicado - HTTP 409

~~~json
{
    "msg": "El código del producto ya existe"
}
~~~

El producto puede conservar su propio codigo.

La comprobacion de unicidad excluye el ID
del producto que se esta actualizando.

La normalizacion de espacios se realiza antes
de comprobar si el codigo esta duplicado.

No se aplica una conversion automatica
a mayusculas o minusculas.

#### Conflicto de integridad - HTTP 409

~~~json
{
    "msg": "Conflicto de integridad en la base de datos"
}
~~~

Si ocurre IntegrityError durante la actualizacion,
se ejecuta db.session.rollback().

Cuando PostgreSQL identifica la restriccion
productos_codigo_key, se devuelve el mensaje
especifico de codigo duplicado.

Los demas conflictos de integridad devuelven
el mensaje generico correspondiente.

#### Content-Type no admitido - HTTP 415

~~~json
{
    "msg": "El Content-Type debe ser application/json"
}
~~~

#### Orden de procesamiento

1. Validar el rango del identificador.
2. Consultar el producto existente.
3. Validar Content-Type y analizar el JSON.
4. Validar el cuerpo mediante ProductoUpdate.
5. Comprobar la unicidad del codigo excluyendo el ID actual.
6. Verificar la existencia de la categoria.
7. Verificar la existencia del proveedor.
8. Asignar los ocho campos editables.
9. Ejecutar commit o rollback ante IntegrityError.
10. Serializar el producto actualizado mediante ProductoResponse.

El orden determina la respuesta cuando una solicitud
contiene varios errores simultaneamente.

Por ejemplo, un producto inexistente devuelve HTTP 404
antes de validar el cuerpo de la solicitud.

Si el codigo esta duplicado y las referencias no existen,
se devuelve primero HTTP 409.

Si la categoria y el proveedor no existen,
se devuelve primero el error de categoria.

#### Integridad referencial

El producto conserva su clave primaria.

Los campos categoria_id y proveedor_id pueden cambiar
si las nuevas referencias existen.

La operacion no modifica los registros de categorias
ni proveedores asociados.

Las restricciones fisicas de PostgreSQL se conservan:

- productos_codigo_key.
- productos_categoria_id_fkey.
- productos_proveedor_id_fkey.
- ck_producto_precio.
- ck_producto_stock.

No se requieren migraciones para esta implementacion.

#### Idempotencia

Repetir una solicitud PUT valida con los mismos datos
produce el mismo estado final del producto,
si no existen cambios concurrentes u otros conflictos.

La operacion no incrementa el stock automaticamente
ni crea registros adicionales.

No se implementa upsert.

#### Implementacion tecnica

El schema ProductoUpdate hereda de ProductoCreate.

Conserva las validaciones existentes y redefine stock
como obligatorio, sin valor predeterminado.

La configuracion extra="forbid" rechaza campos adicionales.

El metodo put se implementa en ProductoDetailResource,
dentro de resources/productoResource.py.

La ruta individual existente se reutiliza sin modificar
el registro de rutas en router/__init__.py.

#### Metodos HTTP permitidos

La ruta individual admite:

- GET.
- PUT.
- HEAD.
- OPTIONS.

La ruta de coleccion conserva GET, POST, HEAD y OPTIONS.

DELETE ya se encuentra implementado.
PATCH permanece pendiente.

#### Limitaciones actuales

- No se implementa autenticacion ni autorizacion.
- No se implementa control de versiones de registros.
- No se implementa bloqueo optimista.
- No se garantiza la resolucion de actualizaciones concurrentes.
- No se verifica la disponibilidad real de la URL de imagen.
- No se comprueba que la URL apunte a una imagen.
- No se modifica la normalizacion de registros historicos.
- No se modifica el contrato de POST productos.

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

### Pruebas de consulta individual de productos

Durante la ampliacion CRUD del modulo de productos
se ejecutaron 27 pruebas funcionales y de regresion
para verificar el endpoint individual por ID.

#### Resumen general de resultados

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| HTTP | 15 | 15 | 0 |
| Regresion | 12 | 12 | 0 |
| Total | 27 | 27 | 0 |

Resumen:

- Pruebas ejecutadas: 27.
- Pruebas superadas: 27.
- Pruebas fallidas: 0.
- Porcentaje de exito: 100 %.

#### Distribucion de pruebas HTTP

| Grupo | Descripcion | Ejecutadas | Superadas |
|---|---|---:|---:|
| A | Productos existentes | 6 | 6 |
| B | Productos inexistentes | 2 | 2 |
| C | Identificadores fuera del rango | 3 | 3 |
| D | Formatos del identificador | 4 | 4 |
| Total | | 15 | 15 |

#### Resultados individuales de pruebas HTTP

| Prueba | Identificador | HTTP esperado | HTTP obtenido | Resultado |
|---|---|---:|---:|---|
| A1 | 1 | 200 | 200 | Superada |
| A2 | 3 | 200 | 200 | Superada |
| A3 | 4 | 200 | 200 | Superada |
| A4 | 5 | 200 | 200 | Superada |
| A5 | 6 | 200 | 200 | Superada |
| A6 | 7 | 200 | 200 | Superada |
| B1 | 999999 | 404 | 404 | Superada |
| B2 | 2147483647 | 404 | 404 | Superada |
| C1 | 0 | 400 | 400 | Superada |
| C2 | 2147483648 | 400 | 400 | Superada |
| C3 | 99999999999999999999 | 400 | 400 | Superada |
| D1 | -1 | 404 | 404 | Superada |
| D2 | abc | 404 | 404 | Superada |
| D3 | 1.5 | 404 | 404 | Superada |
| D4 | 001 | 200 | 200 | Superada |

#### Distribucion de respuestas HTTP

| Codigo HTTP | Esperadas | Obtenidas |
|---|---:|---:|
| 200 OK | 7 | 7 |
| 400 Bad Request | 3 | 3 |
| 404 Not Found | 5 | 5 |
| 500 Internal Server Error | 0 | 0 |
| Total | 15 | 15 |

Las respuestas HTTP 400 y 404 corresponden
a casos negativos esperados y no representan
pruebas fallidas.

#### Distribucion de pruebas de regresion

| Grupo | Descripcion | Ejecutadas | Superadas |
|---|---|---:|---:|
| R-A | Operaciones existentes | 6 | 6 |
| R-B | Proteccion de consultas mediante mocks | 3 | 3 |
| R-C | Integridad y consistencia | 3 | 3 |
| Total | | 12 | 12 |

#### Resultados individuales de regresion

| Prueba | Descripcion | Resultado obtenido | Estado |
|---|---|---|---|
| R1 | Listar productos | HTTP 200, seis productos | Superada |
| R2 | Codigo duplicado | HTTP 409 | Superada |
| R3 | Datos invalidos | HTTP 400, tres errores | Superada |
| R4 | Listar categorias | HTTP 200, seis categorias | Superada |
| R5 | Listar proveedores | HTTP 200, cinco proveedores | Superada |
| R6 | Listar usuarios | HTTP 200, cuatro usuarios | Superada |
| R7 | Identificador cero | HTTP 400, cero llamadas a get | Superada |
| R8 | Identificador superior al maximo | HTTP 400, cero llamadas a get | Superada |
| R9 | Identificador extremadamente grande | HTTP 400, cero llamadas a get | Superada |
| R10 | Integridad de respuestas | Cuatro coincidencias exactas | Superada |
| R11 | POST en ruta individual | HTTP 405 | Superada |
| R12 | Consistencia listado-detalle | Seis coincidencias exactas | Superada |

#### Regresion de validaciones existentes

La prueba R2 confirmo que el codigo duplicado
CONT-001 sigue siendo rechazado con HTTP 409.

La prueba R3 confirmo la validacion de tres campos:

| Campo | Error de Pydantic |
|---|---|
| nombre | string_too_short |
| precio | greater_than_equal |
| stock | greater_than_equal |

La respuesta HTTP 400 conserva la serializacion
correcta de los errores mediante:

~~~python
json.loads(e.json())
~~~

El contexto del error de precio conserva el
limite decimal como string, mientras que el
contexto de stock conserva el limite como entero.

No se produjeron errores HTTP 500.

#### Proteccion de consultas mediante mocks

Las pruebas R7, R8 y R9 utilizaron Flask Test Client
y unittest.mock.patch.object para interceptar
temporalmente db.session.get.

El mock fue configurado para generar AssertionError
si el metodo era llamado.

Las tres pruebas verificaron:

- Codigo HTTP 400.
- Respuesta JSON.
- Mensaje exacto de validacion del identificador.
- Cero llamadas a db.session.get.

~~~python
consulta_mock.assert_not_called()
~~~

| Prueba | Identificador | Llamadas a db.session.get |
|---|---|---:|
| R7 | 0 | 0 |
| R8 | 2147483648 | 0 |
| R9 | 99999999999999999999 | 0 |

La comprobacion demuestra que el metodo interceptado
no fue ejecutado para estos identificadores.

No constituye una auditoria de todas las posibles
operaciones SQL de la aplicacion.

#### Integridad de respuestas: R10

Se verificaron los productos con identificadores
4, 5, 6 y 7 mediante comparaciones exactas
de diccionarios JSON.

| ID | Campos JSON | Precio | Stock | Coincidencia |
|---:|---:|---|---:|---|
| 4 | 9 | 125.50 | 15 | Exacta |
| 5 | 9 | 25.50 | 0 | Exacta |
| 6 | 9 | 0.00 | 0 | Exacta |
| 7 | 9 | 99999999.99 | 2147483647 | Exacta |

Los precios se verificaron como strings y se
compararon mediante Decimal.

Los campos id, stock, categoria_id y proveedor_id
se verificaron como enteros.

Los productos 5 y 6 conservaron los campos
descripcion e imagen_url con valor null.

Tambien conservaron el stock cero.

##### Valores limite del producto ID 7

| Campo | Valor esperado | Valor obtenido |
|---|---:|---:|
| Longitud nombre | 150 | 150 |
| Longitud codigo | 50 | 50 |
| Longitud descripcion | 500 | 500 |
| Longitud imagen_url | 500 | 500 |
| Precio | 99999999.99 | 99999999.99 |
| Stock | 2147483647 | 2147483647 |

Se verificaron las longitudes y el contenido
exacto de los campos mediante assertions.

Resumen de R10:

- Productos verificados: 4.
- Coincidencias exactas: 4.
- Diferencias: 0.
- Precision decimal conservada.
- Campos opcionales correctos.
- Valores limite correctos.

R10 se contabiliza como una sola prueba de
regresion, aunque realiza cuatro solicitudes.

#### Restriccion de metodos HTTP: R11

Se envio una solicitud POST al endpoint:

~~~text
/api/productos/1
~~~

Resultado obtenido:

~~~http
HTTP/1.1 405 METHOD NOT ALLOWED
Content-Type: application/json
Allow: GET, HEAD, OPTIONS
~~~

Respuesta JSON:

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

La prueba confirma el rechazo del metodo POST
en el endpoint individual.

La cabecera Allow confirma los metodos
GET, HEAD y OPTIONS disponibles.

Las verificaciones anteriores corresponden al estado
del endpoint durante la implementacion de GET individual.
Actualmente la ruta admite GET, PUT, DELETE, HEAD y OPTIONS.

#### Consistencia entre listado y detalle: R12

Se recupero el listado general de productos
y se consulto individualmente cada identificador.

Identificadores esperados y obtenidos:

~~~text
[1, 3, 4, 5, 6, 7]
~~~

| Producto ID | HTTP detalle | Campos listado | Campos detalle | Coincidencia |
|---:|---:|---:|---:|---|
| 1 | 200 | 9 | 9 | Exacta |
| 3 | 200 | 9 | 9 | Exacta |
| 4 | 200 | 9 | 9 | Exacta |
| 5 | 200 | 9 | 9 | Exacta |
| 6 | 200 | 9 | 9 | Exacta |
| 7 | 200 | 9 | 9 | Exacta |

Resumen de R12:

- Productos esperados: 6.
- Productos recuperados: 6.
- Coincidencias exactas: 6.
- Diferencias: 0.
- Consistencia listado-detalle verificada.
- Cantidad de productos conservada.

No se observaron productos adicionales despues
de las solicitudes POST rechazadas.

R12 se contabiliza como una sola prueba de
regresion, aunque realiza siete solicitudes:
una al listado y seis a los detalles.

#### Estado de registros durante las pruebas

| Modulo | Registros recuperados |
|---|---:|
| Categorias | 6 |
| Proveedores | 5 |
| Productos | 6 |
| Usuarios | 4 |
| Total | 21 |

Los resultados corresponden a los datos
existentes en el entorno de desarrollo.

#### Alcance y limitaciones de las pruebas

- Las 27 pruebas fueron superadas.
- No se observaron errores HTTP 500.
- No se observaron nuevos registros de productos.
- No se repitio una creacion exitosa de productos.
- No se modificaron modelos ni schemas.
- No se agregaron dependencias.
- No se requirieron migraciones.
- No se verificaron conflictos reales de concurrencia.
- Los errores del router en HTML y los errores
  JSON del resource no se han unificado.
- Los scripts ejecutados no constituyen todavia
  una suite permanente de pruebas automatizadas.
- El porcentaje de exito de las pruebas no
  representa una medicion de cobertura de codigo.

### Pruebas de actualizacion de productos mediante PUT

La implementacion de PUT /api/productos/{id}
fue verificada mediante 200 casos de prueba funcionales
en el entorno de desarrollo.

Las pruebas se distribuyeron en validaciones directas
de Pydantic, solicitudes HTTP y casos de regresion
e integridad.

#### Balance de pruebas funcionales

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Pydantic | 90 | 90 | 0 |
| HTTP | 80 | 80 | 0 |
| Regresion | 30 | 30 | 0 |
| Total | 200 | 200 | 0 |

Pruebas ejecutadas: 200.

Pruebas superadas: 200.

Pruebas fallidas: 0.

Porcentaje de exito: 100 %.

#### Pruebas directas de ProductoUpdate

Se verificaron las validaciones del schema
sin depender de solicitudes HTTP.

| Grupo | Alcance | Ejecutadas | Superadas |
|---|---|---:|---:|
| P-A | Estructura y compatibilidad del schema | 8 | 8 |
| P-B | Campos obligatorios | 7 | 7 |
| P-C | Validaciones de nombre | 7 | 7 |
| P-D | Validaciones de codigo | 7 | 7 |
| P-E | Validaciones de descripcion | 7 | 7 |
| P-F | Validaciones de precio | 14 | 14 |
| P-G | Validaciones de stock | 12 | 12 |
| P-H | Validaciones de imagen_url | 12 | 12 |
| P-I | Validaciones de categoria_id | 6 | 6 |
| P-J | Validaciones de proveedor_id | 6 | 6 |
| P-K | Rechazo de campos adicionales | 4 | 4 |
| Total | | 90 | 90 |

#### Cobertura de validaciones directas

Las pruebas verificaron:

- Herencia de ProductoCreate.
- Existencia de los ocho campos editables.
- Seis campos obligatorios y dos opcionales.
- Eliminacion de espacios exteriores.
- Rechazo de campos adicionales.
- Compatibilidad con ProductoResponse.
- Conservacion del valor predeterminado de stock en POST.
- Obligatoriedad de stock en PUT.
- Limites de longitud de nombre, codigo y descripcion.
- Rechazo de cadenas vacias y valores incompatibles.
- Validacion de precios finitos y no negativos.
- Precision maxima de diez digitos y dos decimales.
- Precio maximo de 99999999.99.
- Stock entero estricto entre cero y 2147483647.
- Rechazo de booleanos, cadenas y flotantes en enteros.
- Validacion y normalizacion de URLs HTTP y HTTPS.
- Limite de 500 caracteres antes y despues de normalizar URL.
- Validacion de identificadores de categoria y proveedor.
- Rechazo de id y otros campos no autorizados.

La existencia de categorias y proveedores se comprueba
en el resource y no mediante el schema Pydantic.

#### Pruebas HTTP de actualizacion

Las pruebas HTTP se realizaron mediante el cliente
de pruebas de Flask conectado a PostgreSQL
en el entorno de desarrollo.

| Grupo | Alcance | Ejecutadas | Superadas |
|---|---|---:|---:|
| H-A | Actualizaciones validas | 12 | 12 |
| H-B | Campos obligatorios y opcionales | 9 | 9 |
| H-C | Identificadores y metodos HTTP | 10 | 10 |
| H-D | Content-Type y procesamiento JSON | 10 | 10 |
| H-E | Validaciones de campos | 20 | 20 |
| H-F | Campos adicionales y normalizacion | 6 | 6 |
| H-G | Unicidad e integridad referencial | 8 | 8 |
| H-H | Verificaciones HTTP complementarias | 5 | 5 |
| Total | | 80 | 80 |

#### Cobertura de las pruebas HTTP

Se verificaron actualizaciones completas,
modificaciones individuales de campos,
cambios de referencias y valores limite.

Las solicitudes validas devolvieron HTTP 200
y conservaron el identificador original.

Se verifico que descripcion e imagen_url
pueden omitirse o enviarse como null.

La omision de stock y de los demas campos obligatorios
produjo errores de validacion HTTP 400.

Se verificaron identificadores fuera de rango,
productos inexistentes y rutas no coincidentes.

Tambien se verificaron solicitudes con:

- Content-Type no admitido.
- JSON malformado o vacio.
- JSON con valores que no representan objetos.
- Tipos application/*+json admitidos por Flask.
- Campos con valores incompatibles.
- Campos adicionales no autorizados.
- Codigos duplicados.
- Referencias inexistentes.

Las comprobaciones de unicidad permitieron conservar
el codigo del propio producto.

Se verifico la prioridad de los errores
segun el orden de procesamiento del resource.

Las solicitudes rechazadas se comprobaron
para detectar modificaciones no esperadas
en los registros de desarrollo.

#### Estados HTTP verificados

| Estado | Alcance |
|---|---|
| 200 | Actualizacion valida |
| 400 | Identificador, JSON o datos invalidos |
| 404 | Registro inexistente o ruta no coincidente |
| 405 | Metodo HTTP no permitido |
| 409 | Conflicto de unicidad o integridad |
| 415 | Content-Type no admitido |

Las respuestas generadas por el enrutador de Flask
pueden presentar un formato diferente
de las respuestas JSON del resource.

#### Pruebas de regresion e integridad

| Grupo | Alcance | Ejecutadas | Superadas |
|---|---|---:|---:|
| R-A | Compatibilidad de endpoints | 8 | 8 |
| R-B | Prioridad de validaciones y errores | 6 | 6 |
| R-C | Conflictos de integridad y rollback | 8 | 8 |
| R-D | Integridad referencial | 5 | 5 |
| R-E | Verificaciones finales de consistencia | 3 | 3 |
| Total | | 30 | 30 |

#### Compatibilidad con operaciones anteriores

Las verificaciones de regresion comprobaron
la continuidad de las operaciones existentes
de consulta y creacion.

Se conservaron las rutas previamente registradas
de categorias, proveedores, productos y usuarios.

La implementacion de PUT productos no modifica
el schema ProductoCreate ni ProductoResponse.

El comportamiento anterior de POST productos
se conserva, incluyendo stock opcional
con valor predeterminado de cero.

#### Conflictos de integridad y rollback

Se utilizaron escenarios simulados de IntegrityError
para comprobar el comportamiento del resource
durante conflictos de integridad.

Se verifico la ejecucion de rollback
y la recuperacion de la sesion de base de datos.

La restriccion productos_codigo_key
permite identificar el conflicto especifico
de codigo duplicado.

Los conflictos de integridad no identificados
mediante esa restriccion reciben HTTP 409
con el mensaje generico correspondiente.

Estas verificaciones no equivalen a pruebas
de concurrencia real entre transacciones independientes.

#### Integridad referencial

Se verifico la posibilidad de actualizar
categoria_id y proveedor_id utilizando
referencias existentes.

Se comprobaron las relaciones ORM
y la conservacion de las restricciones fisicas
de PostgreSQL.

La actualizacion de productos no modifica
los registros de categorias ni proveedores.

No se modificaron las claves primarias
de los productos utilizados en las pruebas.

#### Relaciones originales de los productos

| Producto ID | Categoria ID | Proveedor ID |
|---:|---:|---:|
| 1 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 2 | 5 |
| 5 | 1 | 6 |
| 6 | 1 | 7 |
| 7 | 2 | 1 |

Las referencias originales se utilizaron
como estado de control para las verificaciones
de integridad y restauracion.

#### Conservacion de los registros de desarrollo

| Modulo | Registros |
|---|---:|
| Categorias | 6 |
| Proveedores | 5 |
| Productos | 6 |
| Usuarios | 4 |
| Total | 21 |

Durante las pruebas se utilizaron respaldos
temporales del estado inicial de los registros.

Las modificaciones temporales de productos
se restauraron mediante el endpoint PUT.

Las verificaciones posteriores comprobaron
la conservacion de los registros y sus relaciones.

Los respaldos temporales de pruebas
no forman parte del repositorio Git.

#### Balance final de PUT productos

| Indicador | Resultado |
|---|---|
| Pruebas directas de Pydantic | 90 de 90 |
| Pruebas HTTP | 80 de 80 |
| Pruebas de regresion | 30 de 30 |
| Total de pruebas funcionales | 200 de 200 |
| Pruebas fallidas | 0 |
| Porcentaje de exito | 100 % |
| Migraciones requeridas | No |
| Modificacion del router | No |
| Modificacion del modelo ORM | No |

#### Criterios de contabilizacion

Cada caso funcional se contabiliza una sola vez.

Un caso puede contener varias solicitudes HTTP
y varias comprobaciones internas.

Las verificaciones preliminares, estructurales,
documentales y complementarias no se incluyen
en las 200 pruebas funcionales.

Las ejecuciones repetidas de un mismo caso
no incrementan el total de pruebas.

#### Limitaciones de las pruebas

- Los resultados corresponden al entorno de desarrollo.
- No representan una cobertura completa del backend.
- No constituyen una suite automatizada permanente.
- No se verificaron conflictos concurrentes reales.
- No se realizaron pruebas de carga o rendimiento.
- No se implementaron pruebas de autenticacion.
- No se verifico la disponibilidad real de imagenes.
- No se modificaron registros historicos de forma permanente.
- No se implementaron DELETE ni PATCH.

### DELETE /api/productos/{id}

Permite eliminar físicamente un registro de productos
mediante su identificador.

#### Parámetros de la ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | Integer | Sí | Identificador del registro |

El identificador debe encontrarse entre 1 y 2147483647.

La solicitud DELETE no requiere un cuerpo JSON.

#### Ejemplo de solicitud

~~~bash
curl -X DELETE http://127.0.0.1:5000/api/productos/1
~~~

Advertencia: la eliminación es física.
Utilizar exclusivamente identificadores de prueba
cuya eliminación esté autorizada.

#### Respuestas del resource

##### HTTP 200

~~~json
{
  "msg": "El producto se eliminó correctamente"
}
~~~

##### HTTP 400

~~~json
{
  "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

##### HTTP 404

~~~json
{
  "msg": "El producto no existe"
}
~~~

##### HTTP 409

~~~json
{
  "msg": "Conflicto de integridad en la base de datos"
}
~~~

#### Códigos HTTP

| Código HTTP | Descripción |
|---|---|
| 200 | Registro eliminado correctamente |
| 400 | Identificador fuera del rango permitido |
| 404 | Registro inexistente o ruta no reconocida |
| 405 | Método HTTP no permitido |
| 409 | Conflicto de integridad |

Después de una eliminación exitosa, GET y DELETE
sobre el mismo identificador devuelven HTTP 404.

Los identificadores negativos y no numéricos
son rechazados por el enrutamiento mediante HTTP 404.

DELETE sobre /api/productos sin identificador
devuelve HTTP 405.

La ruta individual admite GET, PUT, DELETE, HEAD y OPTIONS.

Las respuestas de enrutamiento pueden tener
una estructura diferente de las del resource.

#### Integridad referencial

No se utiliza eliminación en cascada.

Eliminar un producto no elimina su categoría,
su proveedor ni otros productos.

Las pruebas verificaron la conservación de
los registros relacionados.

#### Implementación técnica

- Archivo: resources/productoResource.py.
- Clase: ProductoDetailResource.
- Método: delete(self, id).
- Modelo: Producto.
- Consulta: db.session.get(Producto, id).
- Eliminación: db.session.delete(producto).
- Confirmación: db.session.commit().
- Recuperación: db.session.rollback() ante IntegrityError.

No se requieren nuevos schemas de Pydantic,
migraciones ni modificaciones del router.

#### Resultados de validación

| Grupo de verificaciones | Aprobadas |
|---|---:|
| Auditoría estática | 10 |
| Registro HTTP | 10 |
| Eliminación e identificadores | 20 |
| Integridad referencial o aislamiento | 20 |
| Recuperación transaccional simulada | 20 |
| Regresión del módulo | 30 |
| Total | 110 |

- Verificaciones funcionales: 90.
- Verificaciones complementarias: 20.
- Verificaciones fallidas: 0.
- Porcentaje de éxito: 100 %.

Las pruebas utilizaron registros temporales controlados.
Se verificó la ausencia de residuos de dichas ejecuciones.

La recuperación transaccional se comprobó mediante
IntegrityError simulado después de flush().

Esto no sustituye las pruebas reales de concurrencia
ni representa cobertura completa del código.

#### Consideraciones de seguridad

La eliminación es física y no implementa borrado lógico.

Actualmente no existe autenticación ni autorización
para proteger esta operación.

Utilizar únicamente en entornos controlados.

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

### GET /api/users/{id}

Permite consultar un usuario individual mediante su identificador.

#### Parámetros de ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | integer | Sí | Identificador del usuario entre 1 y 2147483647. |

La petición no requiere un cuerpo JSON.

#### Ejemplo de petición

~~~bash
curl -i http://127.0.0.1:5000/api/users/1
~~~

#### Respuesta exitosa — HTTP 200 OK

~~~json
{
    "id": 1,
    "username": "usuario_prueba",
    "email": "usuario.prueba@example.com"
}
~~~

La respuesta contiene un objeto JSON individual, no una lista.

#### Códigos de respuesta

| Código HTTP | Descripción |
|---|---|
| 200 OK | Usuario encontrado correctamente. |
| 400 Bad Request | Identificador entero fuera del rango permitido. |
| 404 Not Found | Usuario inexistente o formato de ruta no reconocido. |
| 405 Method Not Allowed | Método HTTP no permitido en la ruta individual. |

#### Usuario inexistente — HTTP 404

Ejemplo:

~~~bash
curl -i http://127.0.0.1:5000/api/users/999999
~~~

Respuesta:

~~~json
{
    "msg": "El usuario no existe"
}
~~~

#### Identificador fuera de rango — HTTP 400

Ejemplo:

~~~bash
curl -i http://127.0.0.1:5000/api/users/0
~~~

Respuesta:

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

#### Comportamiento de identificadores

| Identificador | HTTP esperado | Formato de respuesta |
|---|---|---|
| 1, 2, 3, 4 | 200 | JSON |
| 999999 | 404 | JSON |
| 2147483647 | 404 si no existe | JSON |
| 0 | 400 | JSON |
| 2147483648 | 400 | JSON |
| 99999999999999999999 | 400 | JSON |
| -1 | 404 | HTML |
| abc | 404 | HTML |
| 1.5 | 404 | HTML |
| 001 | 200 para el usuario ID 1 | JSON |

Los identificadores negativos, alfabéticos y decimales no
coinciden con el convertidor entero predeterminado de Flask.
Por ello, el error HTTP 404 se genera en el enrutamiento
y conserva el formato HTML predeterminado.

Los identificadores con ceros a la izquierda son convertidos
a enteros. Por ejemplo, 001 se interpreta como 1.

#### Implementación técnica

- Resource: `UserDetailResource`.
- Modelo: `UserModel`.
- Schema de respuesta: `UserResponse`.
- Ruta Flask: `/api/users/<int:id>`.
- Consulta mediante `db.session.get(UserModel, id)`.
- Validación preventiva del rango antes de invocar
  `db.session.get()`.
- Serialización mediante `model_validate()` con
  `from_attributes=True` y `model_dump(mode="json")`.
- Conservación de los campos `id`, `username` y `email`.
- Operación de solo lectura.

#### Métodos HTTP permitidos

La ruta individual admite actualmente GET, PUT, DELETE, HEAD y OPTIONS.

Una petición POST sobre esta ruta devuelve HTTP 405
Method Not Allowed.

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

La cabecera Allow contiene GET, PUT, DELETE, HEAD y OPTIONS.

La operación de actualización mediante PUT ya está implementada.
La eliminación mediante DELETE ya está implementada.

#### Consideraciones de seguridad

El endpoint todavía no dispone de autenticación ni autorización.

Debido a que la respuesta incluye el correo electrónico
del usuario, su uso debe mantenerse en el entorno local
de desarrollo hasta implementar los controles de acceso.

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


### PUT /api/users/{id}

Permite actualizar el nombre de usuario y el correo
electrónico de un usuario existente mediante su identificador.

La operación requiere ambos campos editables. No admite
actualizaciones parciales ni campos adicionales.

#### Parámetros de ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | integer | Sí | Identificador entre 1 y 2147483647. |

El rango se valida antes de consultar la base de datos.

Si el identificador es válido, pero el usuario no existe,
se devuelve HTTP 404 antes de procesar el cuerpo JSON.

#### Cabeceras de la solicitud

Se recomienda utilizar:

~~~http
Content-Type: application/json
~~~

El resource utiliza request.get_json() para procesar
el cuerpo de la solicitud. Los tipos de contenido no
reconocidos como JSON generan HTTP 415.

#### Validación de campos

| Campo | Tipo | Obligatorio | Validación |
|---|---|---|---|
| username | string | Sí | De 1 a 80 caracteres, único |
| email | string (EmailStr) | Sí | Formato válido, máximo 120 caracteres, único |

UserUpdate hereda las validaciones de UserCreate y
establece extra="forbid" para rechazar campos adicionales.

Los campos id, password, role y cualquier otro campo
no declarado en UserUpdate se rechazan con HTTP 400.

No se admiten cuerpos vacíos como objeto, valores nulos,
campos obligatorios ausentes ni tipos incompatibles.

#### Normalización de datos

- Se eliminan los espacios externos del username.
- EmailStr valida y normaliza el correo electrónico.
- El dominio del correo se normaliza a minúsculas.
- La longitud máxima del correo es de 120 caracteres.
- La normalización precede al control de duplicados.

#### Ejemplo de petición

Ejemplo ilustrativo para un usuario existente:

~~~bash
curl -i -X PUT http://127.0.0.1:5000/api/users/1 \
  -H "Content-Type: application/json" \
  -d '{"username":"usuario_actualizado","email":"actualizado@example.com"}'
~~~

La ejecución de este ejemplo modifica los datos del
usuario indicado si la solicitud es válida.

#### Respuesta exitosa — HTTP 200 OK

~~~json
{
    "id": 1,
    "username": "usuario_actualizado",
    "email": "actualizado@example.com"
}
~~~

La respuesta contiene un objeto JSON individual
serializado mediante UserResponse.

El identificador del usuario se conserva.

#### Códigos de respuesta

| Código HTTP | Descripción |
|---|---|
| 200 OK | Usuario actualizado correctamente. |
| 400 Bad Request | Identificador fuera de rango, JSON inválido o datos inválidos. |
| 404 Not Found | Usuario inexistente o ruta no reconocida. |
| 405 Method Not Allowed | Método HTTP no permitido en la ruta. |
| 409 Conflict | Username duplicado, email duplicado o conflicto de integridad. |
| 415 Unsupported Media Type | Tipo de contenido no admitido como JSON. |

El código 405 corresponde al enrutamiento HTTP y no
a un retorno explícito del método PUT.

#### Identificador fuera de rango — HTTP 400

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

#### Usuario inexistente — HTTP 404

~~~json
{
    "msg": "El usuario no existe"
}
~~~

#### JSON inválido — HTTP 400

~~~json
{
    "msg": "JSON inválido"
}
~~~

#### Datos inválidos — HTTP 400

La respuesta contiene el mensaje "Datos inválidos"
y una lista denominada errores con los detalles
generados por Pydantic.

Los errores se convierten a estructuras compatibles
con JSON mediante json.loads(e.json()).

Se contemplan los siguientes escenarios:

- Campos obligatorios ausentes.
- Campos adicionales no permitidos.
- Tipos de datos incompatibles.
- Username vacío o compuesto únicamente por espacios.
- Username superior a 80 caracteres.
- Correo electrónico inválido.
- Correo electrónico superior a 120 caracteres.
- Cuerpo JSON incompatible con el schema.

#### Tipo de contenido no admitido — HTTP 415

~~~json
{
    "msg": "El Content-Type debe ser application/json"
}
~~~

#### Username duplicado — HTTP 409

~~~json
{
    "msg": "El nombre de usuario ya existe"
}
~~~

#### Email duplicado — HTTP 409

~~~json
{
    "msg": "El correo ya existe"
}
~~~

#### Conflicto de integridad — HTTP 409

~~~json
{
    "msg": "Conflicto de integridad en la base de datos"
}
~~~

#### Control de duplicados

Las consultas de duplicidad excluyen el identificador
del usuario que se está actualizando.

Esto permite conservar su username y su email actuales
si no pertenecen también a otro usuario.

El username se verifica antes que el correo electrónico.

La comprobación previa no sustituye las restricciones
de unicidad de la base de datos.

#### Persistencia y rollback

Después de validar los datos y verificar duplicados,
se asignan los nuevos valores de username y email.

La persistencia se realiza mediante db.session.commit().

Si ocurre una excepción IntegrityError dentro del
bloque de actualización, se ejecuta db.session.rollback().

El resource identifica las siguientes restricciones:

| Restricción | Mensaje HTTP 409 |
|---|---|
| users_username_key | El nombre de usuario ya existe |
| users_email_key | El correo ya existe |
| Otra o no identificada | Conflicto de integridad en la base de datos |

#### Orden de procesamiento

1. Validar el rango del identificador.
2. Consultar el usuario.
3. Procesar el cuerpo JSON.
4. Validar mediante UserUpdate.
5. Verificar duplicidad del username.
6. Verificar duplicidad del email.
7. Asignar los datos normalizados.
8. Ejecutar commit.
9. Serializar la respuesta mediante UserResponse.

#### Implementación técnica

- Resource: UserDetailResource.
- Modelo: UserModel.
- Schema de entrada: UserUpdate.
- Schema de respuesta: UserResponse.
- Ruta Flask: `/api/users/<int:id>`.
- Consulta mediante db.session.get(UserModel, id).
- Persistencia mediante db.session.commit().
- Manejo de IntegrityError mediante rollback.
- Serialización mediante model_validate() con
  from_attributes=True y model_dump(mode="json").

#### Limitaciones y consideraciones de seguridad

- El método no implementa autenticación ni autorización.
- Debe mantenerse en el entorno local de desarrollo
  hasta incorporar controles de acceso adecuados.
- No permite actualizar contraseñas ni roles.
- No implementa actualizaciones parciales mediante PATCH.
- EmailStr no garantiza la existencia real del buzón.
- La normalización del dominio no implica que todo
  el correo sea insensible a mayúsculas y minúsculas.
- No se modifican los identificadores de usuarios.
- Los errores no contemplados explícitamente por el
  resource no forman parte de los retornos controlados.


### Pruebas de consulta individual de usuarios

Durante la implementación del endpoint individual de usuarios
se ejecutaron pruebas HTTP y pruebas de regresión funcional
en el entorno local de desarrollo.

#### Balance general de pruebas

| Tipo de prueba | Ejecutadas | Superadas | Fallidas |
|---|---:|---:|---:|
| Pruebas HTTP | 13 | 13 | 0 |
| Pruebas de regresión | 12 | 12 | 0 |
| Total | 25 | 25 | 0 |

- Pruebas ejecutadas: 25.
- Pruebas superadas: 25.
- Pruebas fallidas: 0.
- Tasa de éxito: 100 %.

#### Pruebas HTTP de consulta individual

| Prueba | Identificador | HTTP esperado | HTTP obtenido | Resultado |
|---|---|---:|---:|---|
| A1 | 1 | 200 | 200 | Superada |
| A2 | 2 | 200 | 200 | Superada |
| A3 | 3 | 200 | 200 | Superada |
| A4 | 4 | 200 | 200 | Superada |
| B1 | 999999 | 404 | 404 | Superada |
| B2 | 2147483647 | 404 | 404 | Superada |
| C1 | 0 | 400 | 400 | Superada |
| C2 | 2147483648 | 400 | 400 | Superada |
| C3 | 99999999999999999999 | 400 | 400 | Superada |
| D1 | -1 | 404 | 404 | Superada |
| D2 | abc | 404 | 404 | Superada |
| D3 | 1.5 | 404 | 404 | Superada |
| D4 | 001 | 200 | 200 | Superada |

#### Resultados por grupo HTTP

| Grupo | Descripción | Superadas | Fallidas |
|---|---|---:|---:|
| A | Usuarios existentes | 4 | 0 |
| B | Usuarios inexistentes | 2 | 0 |
| C | Identificadores fuera de rango | 3 | 0 |
| D | Formatos de identificadores | 4 | 0 |
| Total | | 13 | 0 |

#### Distribución de respuestas HTTP

| Código HTTP | Cantidad |
|---|---:|
| 200 OK | 5 |
| 400 Bad Request | 3 |
| 404 Not Found | 5 |
| 500 Internal Server Error | 0 |
| Total | 13 |

Todas las respuestas coincidieron con el contrato
establecido para el endpoint.

Los casos B1 y B2 devolvieron errores JSON generados
por el resource.

Los casos C1, C2 y C3 devolvieron errores JSON de
validación preventiva del identificador.

Los casos D1, D2 y D3 devolvieron errores HTML
generados por el enrutamiento de Flask.

El caso D4 recuperó correctamente el usuario ID 1.

#### Pruebas de regresión

| Prueba | Verificación | Resultado |
|---|---|---|
| R1 | Listar usuarios existentes | HTTP 200 |
| R2 | Username duplicado | HTTP 409 |
| R3 | Datos inválidos | HTTP 400 |
| R4 | Listar categorías | HTTP 200 |
| R5 | Listar proveedores | HTTP 200 |
| R6 | Listar productos | HTTP 200 |
| R7 | ID cero sin invocar el método de consulta | HTTP 400 |
| R8 | ID superior al máximo sin invocar el método de consulta | HTTP 400 |
| R9 | ID extremadamente grande sin invocar el método de consulta | HTTP 400 |
| R10 | Integridad de datos y serialización | 4/4 usuarios correctos |
| R11 | POST sobre la ruta individual | HTTP 405 |
| R12 | Consistencia entre colección y detalle | 4/4 coincidencias |

Las 12 pruebas de regresión fueron superadas.

#### Resultados por grupo de regresión

| Grupo | Descripción | Superadas | Fallidas |
|---|---|---:|---:|
| R-A | Regresión de endpoints existentes | 6 | 0 |
| R-B | Validación preventiva mediante mocks | 3 | 0 |
| R-C | Integridad y consistencia funcional | 3 | 0 |
| Total | | 12 | 0 |

#### Regresión de endpoints existentes

Se verificó que las operaciones de colección
continúan funcionando correctamente.

| Colección | HTTP | Registros recuperados |
|---|---:|---:|
| Usuarios | 200 | 4 |
| Categorías | 200 | 6 |
| Proveedores | 200 | 5 |
| Productos | 200 | 6 |
| Total de registros | | 21 |

La prueba R2 confirmó que el username duplicado
continúa devolviendo HTTP 409 con el mensaje:

~~~json
{
    "msg": "El nombre de usuario ya existe"
}
~~~

La prueba R3 confirmó que un username compuesto
únicamente por espacios y un correo inválido
devuelven HTTP 400.

Se verificaron los siguientes errores de Pydantic:

| Campo | Tipo de error |
|---|---|
| username | string_too_short |
| email | value_error |

#### Validación preventiva mediante mocks

Las pruebas R7, R8 y R9 se ejecutaron mediante
`app.test_client()` y `unittest.mock.patch.object()`.

Se interceptó temporalmente `db.session.get()` para
detectar cualquier llamada al método durante el
procesamiento de identificadores fuera de rango.

| Prueba | Identificador | HTTP | Llamadas al mock |
|---|---|---:|---:|
| R7 | 0 | 400 | 0 |
| R8 | 2147483648 | 400 | 0 |
| R9 | 99999999999999999999 | 400 | 0 |
| Total de llamadas | | | 0 |

Las tres respuestas devolvieron exactamente:

~~~json
{
    "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

Se utilizó `assert_not_called()` para confirmar
que el método interceptado no fue invocado.

Esta comprobación demuestra la ausencia de llamadas
a `db.session.get()` en los casos evaluados, pero
no constituye una auditoría de todas las operaciones SQL.

#### Integridad de datos y serialización

La prueba R10 verificó los cuatro usuarios existentes.

| ID | Username | Email |
|---:|---|---|
| 1 | usuario_prueba | usuario.prueba@example.com |
| 2 | usuario_prueba2 | usuario.prueba2@example.com |
| 3 | usuario_prueba3 | usuario.prueba3@example.com |
| 4 | usuario_validado | usuario.validado@example.com |

Se comprobaron los campos exactos de `UserResponse`
y los tipos de datos correspondientes:

| Campo | Tipo |
|---|---|
| id | int |
| username | str |
| email | str |

Resultados de R10:

- Usuarios esperados: 4.
- Usuarios verificados: 4.
- Errores: 0.
- Datos originales conservados.

#### Restricción de métodos HTTP

La prueba R11 ejecutó una petición POST sobre
la ruta individual `/api/users/1`.

Se obtuvo HTTP 405 Method Not Allowed.

La respuesta tuvo formato JSON:

~~~json
{
    "message": "The method is not allowed for the requested URL."
}
~~~

La cabecera Allow contenía GET, HEAD y OPTIONS,
sin incluir POST.

#### Consistencia entre colección y detalle

La prueba R12 comparó los objetos recuperados mediante
`GET /api/users` con las respuestas individuales de
`GET /api/users/{id}`.

| ID | HTTP individual | Coincidencia exacta |
|---:|---:|---|
| 1 | 200 | Sí |
| 2 | 200 | Sí |
| 3 | 200 | Sí |
| 4 | 200 | Sí |

Resultados de R12:

- Usuarios esperados: 4.
- Usuarios recuperados: 4.
- Coincidencias exactas: 4.
- Diferencias: 0.
- Registros adicionales: 0.

No se observaron registros adicionales después
de las peticiones POST rechazadas en R2, R3 y R11.

#### Alcance y limitaciones de las pruebas

- Las pruebas se realizaron en el entorno local
  de desarrollo.
- Se utilizaron peticiones HTTP mediante curl y
  scripts temporales con Flask test_client.
- Las pruebas R10 y R12 se contabilizaron como un
  caso de regresión cada una, aunque realizaron
  múltiples consultas.
- Las verificaciones estructurales y preliminares
  no se incluyen en las 25 pruebas funcionales.
- No se repitió una creación exitosa de usuarios.
- No se repitió específicamente la validación
  de duplicidad del correo electrónico.
- No se observaron nuevos registros de usuarios.
- No se modificaron modelos, schemas ni dependencias.
- No se requirieron migraciones.
- No se evaluaron autenticación ni autorización.
- Todavía no existe una suite permanente de pruebas
  automatizadas como resultado de esta actividad.
- La tasa de éxito no representa una medición
  de cobertura de código.

### DELETE /api/users/{id}

Permite eliminar físicamente un registro de usuarios
mediante su identificador.

#### Parámetros de la ruta

| Parámetro | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| id | Integer | Sí | Identificador del registro |

El identificador debe encontrarse entre 1 y 2147483647.

La solicitud DELETE no requiere un cuerpo JSON.

#### Ejemplo de solicitud

~~~bash
curl -X DELETE http://127.0.0.1:5000/api/users/1
~~~

Advertencia: la eliminación es física.
Utilizar exclusivamente identificadores de prueba
cuya eliminación esté autorizada.

#### Respuestas del resource

##### HTTP 200

~~~json
{
  "msg": "El usuario se eliminó correctamente"
}
~~~

##### HTTP 400

~~~json
{
  "msg": "El ID debe estar entre 1 y 2147483647"
}
~~~

##### HTTP 404

~~~json
{
  "msg": "El usuario no existe"
}
~~~

##### HTTP 409

~~~json
{
  "msg": "Conflicto de integridad en la base de datos"
}
~~~

#### Códigos HTTP

| Código HTTP | Descripción |
|---|---|
| 200 | Registro eliminado correctamente |
| 400 | Identificador fuera del rango permitido |
| 404 | Registro inexistente o ruta no reconocida |
| 405 | Método HTTP no permitido |
| 409 | Conflicto de integridad |

Después de una eliminación exitosa, GET y DELETE
sobre el mismo identificador devuelven HTTP 404.

Los identificadores negativos y no numéricos
son rechazados por el enrutamiento mediante HTTP 404.

DELETE sobre /api/users sin identificador
devuelve HTTP 405.

La ruta individual admite GET, PUT, DELETE, HEAD y OPTIONS.

Las respuestas de enrutamiento pueden tener
una estructura diferente de las del resource.

#### Integridad referencial

No se utiliza eliminación en cascada.

La eliminación de un usuario no elimina otros usuarios,
categorías, proveedores ni productos.

En el esquema inspeccionado, users no presenta
claves foráneas entrantes ni salientes.

#### Implementación técnica

- Archivo: resources/userResource.py.
- Clase: UserDetailResource.
- Método: delete(self, id).
- Modelo: UserModel.
- Consulta: db.session.get(UserModel, id).
- Eliminación: db.session.delete(user).
- Confirmación: db.session.commit().
- Recuperación: db.session.rollback() ante IntegrityError.

No se requieren nuevos schemas de Pydantic,
migraciones ni modificaciones del router.

#### Resultados de validación

| Grupo de verificaciones | Aprobadas |
|---|---:|
| Auditoría estática | 10 |
| Registro HTTP | 10 |
| Eliminación e identificadores | 20 |
| Integridad referencial o aislamiento | 20 |
| Recuperación transaccional simulada | 20 |
| Regresión del módulo | 30 |
| Total | 110 |

- Verificaciones funcionales: 90.
- Verificaciones complementarias: 20.
- Verificaciones fallidas: 0.
- Porcentaje de éxito: 100 %.

Las pruebas utilizaron registros temporales controlados.
Se verificó la ausencia de residuos de dichas ejecuciones.

La recuperación transaccional se comprobó mediante
IntegrityError simulado después de flush().

Esto no sustituye las pruebas reales de concurrencia
ni representa cobertura completa del código.

#### Consideraciones de seguridad

La eliminación es física y no implementa borrado lógico.

Actualmente no existe autenticación ni autorización
para proteger esta operación.

Utilizar únicamente en entornos controlados.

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
| 200 | Consulta, actualización o eliminación exitosa |
| 201 | Registro creado o imagen almacenada |
| 400 | Datos inválidos, JSON inválido o identificador fuera de rango |
| 401 | JWT ausente o expirado en el endpoint de imágenes |
| 404 | Recurso solicitado o relacionado no encontrado |
| 405 | Método HTTP no permitido |
| 409 | Conflicto de datos, registros asociados o integridad |
| 413 | Archivo o solicitud demasiado grande |
| 415 | Tipo de contenido no admitido |
| 422 | JWT inválido en el endpoint de imágenes |
| 502 | Error del proveedor de almacenamiento |

Estos códigos resumen las respuestas documentadas
de la API y no representan todos los posibles
errores del servidor.

Las respuestas HTTP 405 se generan cuando Flask
rechaza un método no permitido para una ruta.

El código HTTP 415 también se contempla explícitamente
en los resources que controlan el tipo de contenido
de las solicitudes JSON, como PUT de usuarios.

La estructura de los errores puede variar según
su origen. Los resources pueden utilizar la clave
msg, mientras que Flask-RESTful puede utilizar
la clave message.

En DELETE, HTTP 409 puede indicar que una categoría
o un proveedor tiene productos asociados.

También puede indicar un conflicto de integridad
durante la eliminación. Ante IntegrityError,
el resource ejecuta rollback de la transacción.

DELETE no requiere un cuerpo JSON.

El endpoint de imágenes puede devolver errores de JWT
con la clave msg. Los errores generados por Flask o
Flask-RESTful pueden presentar una estructura diferente.

Consultar la sección 12 para las validaciones de archivos
y los códigos específicos de almacenamiento.

## 8. Orden recomendado de registro

Para registrar productos correctamente:

1. Crear una categoría.
2. Crear un proveedor.
3. Obtener los identificadores de ambos registros.
4. Opcionalmente, cargar una imagen mediante POST /api/imagenes.
5. Crear el producto utilizando dichos identificadores y,
   cuando corresponda, la imagen_url devuelta por Cloudinary.
6. Consultar la lista de productos.

Los identificadores de los ejemplos son ilustrativos
y deben reemplazarse por los valores reales.

### Orden recomendado de eliminación

1. Identificar los productos asociados a la categoría o proveedor.
2. Eliminar o reasignar los productos de forma autorizada.
3. Eliminar la categoría o el proveedor cuando no tenga dependencias.
4. Verificar el resultado mediante GET.

Los usuarios pueden eliminarse independientemente
en el esquema actual.

No existe eliminación en cascada.

La eliminación física debe realizarse únicamente
sobre registros cuya eliminación esté autorizada.

La eliminación de un producto no elimina automáticamente
su imagen de Cloudinary. El reemplazo de imagen_url tampoco
elimina el archivo anterior.

## 9. Mejoras pendientes

- [x] Implementar consulta individual de categorías por ID.
- [x] Implementar CategoriaDetailResource.
- [x] Registrar la ruta individual de categorías.
- [x] Validar el rango de identificadores de categorías.
- [x] Verificar los formatos del identificador en Flask.
- [x] Verificar las 15 pruebas HTTP de consulta individual.
- [x] Verificar las 12 pruebas de regresión de consulta individual.
- [x] Verificar la protección del método de consulta por ID.
- [x] Verificar la consistencia entre listado y detalle de categorías.
- [x] Verificar el rechazo de POST en el endpoint individual.
- [x] Implementar consulta individual de proveedores por ID.
- [x] Implementar ProveedorDetailResource.
- [x] Registrar la ruta individual de proveedores.
- [x] Validar el rango de identificadores de proveedores.
- [x] Verificar los formatos del identificador en Flask para proveedores.
- [x] Verificar las 14 pruebas HTTP de consulta individual de proveedores.
- [x] Verificar las 12 pruebas de regresion de consulta individual de proveedores.
- [x] Verificar la proteccion del metodo de consulta por ID de proveedores.
- [x] Verificar la consistencia entre listado y detalle de proveedores.
- [x] Verificar el rechazo de POST en el endpoint individual de proveedores.
- [x] Implementar consulta individual de productos por ID.
- [x] Implementar ProductoDetailResource.
- [x] Registrar la ruta individual de productos.
- [x] Validar el rango de identificadores de productos.
- [x] Verificar los formatos del identificador en Flask para productos.
- [x] Verificar las 15 pruebas HTTP de consulta individual de productos.
- [x] Verificar las 12 pruebas de regresion de consulta individual de productos.
- [x] Verificar la proteccion del metodo de consulta por ID de productos.
- [x] Verificar la consistencia entre listado y detalle de productos.
- [x] Verificar el rechazo de POST en el endpoint individual de productos.
- [x] Implementar UserDetailResource para la consulta individual de usuarios.
- [x] Registrar GET /api/users/{id}.
- [x] Validar preventivamente el rango del ID de usuarios.
- [x] Consultar usuarios mediante db.session.get(UserModel, id).
- [x] Serializar la consulta individual mediante UserResponse.
- [x] Gestionar respuestas HTTP 400 y 404 en la consulta individual de usuarios.
- [x] Verificar formatos y casos limite de identificadores de usuarios.
- [x] Superar las 13 pruebas HTTP de consulta individual de usuarios.
- [x] Superar las 12 pruebas de regresión de consulta individual de usuarios.
- [x] Verificar la integridad y consistencia entre colección y detalle de usuarios.
- [x] Revisar rutas y repositorio para PUT de categorias.
- [x] Revisar resource, schema y modelo de categorias.
- [x] Definir el contrato HTTP de actualizacion de categorias.
- [x] Implementar CategoriaUpdate con 30 pruebas Pydantic superadas.
- [x] Implementar PUT /api/categorias/{id}.
- [x] Verificar el registro HTTP del metodo PUT de categorias.
- [x] Superar 40 pruebas HTTP de actualizacion de categorias.
- [x] Superar 20 pruebas de regresion e integridad de PUT categorias.
- [x] Completar la documentacion de PUT categorias.
- [x] Realizar commit, push y sincronizacion de PUT categorias.
- [x] Revisar rutas y repositorio para PUT de proveedores.
- [x] Revisar resource, schema y modelo de proveedores.
- [x] Definir el contrato HTTP de actualizacion de proveedores.
- [x] Implementar ProveedorUpdate con 60 pruebas Pydantic superadas.
- [x] Implementar PUT /api/proveedores/{id}.
- [x] Verificar el registro HTTP del metodo PUT de proveedores.
- [x] Superar 66 pruebas HTTP de actualizacion de proveedores.
- [x] Superar 22 pruebas de regresion e integridad de PUT proveedores.
- [x] Completar la documentacion de PUT proveedores.
- [x] Realizar commit, push y sincronizacion de PUT proveedores.
- [x] Revisar rutas y repositorio para PUT de productos.
- [x] Revisar resource, schema y modelo de productos.
- [x] Definir el contrato HTTP de actualizacion de productos.
- [x] Implementar ProductoUpdate con 90 pruebas Pydantic superadas.
- [x] Implementar PUT /api/productos/{id}.
- [x] Verificar el registro HTTP del metodo PUT de productos.
- [x] Superar 80 pruebas HTTP de actualizacion de productos.
- [x] Superar 30 pruebas de regresion e integridad de PUT productos.
- [x] Completar la documentacion de PUT productos.
- [x] Realizar commit, push y sincronizacion de PUT productos.
- [x] Implementar actualizacion de usuarios mediante PUT.
- [x] Implementar actualización de registros mediante PUT.
- [x] Implementar eliminación de registros mediante DELETE.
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
- [ ] Verificar el manejo de IntegrityError simulado en POST productos.

- [x] Validar campos vacíos y longitudes máximas en categorías.
- [x] Implementar la normalización de datos en categorías.
- [x] Validar los campos opcionales de categorías.
- [x] Mejorar la serialización de errores de categorías.
- [x] Implementar el manejo de integridad y rollback en categorías.
- [x] Verificar las validaciones directas de Pydantic en categorías.
- [x] Verificar las validaciones HTTP en categorías.
- [x] Verificar regresiones después de fortalecer CategoriaCreate.
- [x] Verificar nombres duplicados después de la normalización.
- [x] Verificar la prioridad de las validaciones de categorías.
- [x] Verificar los límites de almacenamiento de categorías.
- [x] Verificar el manejo de IntegrityError simulado en categorías.
- [x] Verificar la consulta posterior al rollback simulado.
- [ ] Revisar la normalización de registros históricos de categorías.
- [ ] Verificar la unicidad de categorías con diferencias de mayúsculas y minúsculas.

- [ ] Retirar de forma controlada los registros de prueba.
- [x] Revisar el manejo de integridad en proveedores.
- [x] Verificar la serialización de usuarios.
- [x] Implementar el manejo de integridad y rollback en usuarios.
- [x] Verificar el manejo de IntegrityError simulado en usuarios.
- [ ] Verificar el manejo de IntegrityError simulado en proveedores.
- [ ] Verificar conflictos reales de integridad y concurrencia.
- [x] Configurar Cloudinary mediante variables de entorno.
- [x] Implementar el servicio de almacenamiento de imágenes.
- [x] Implementar POST /api/imagenes.
- [x] Proteger el endpoint de imágenes mediante JWT.
- [x] Validar formatos y contenido binario mediante Pillow.
- [x] Controlar límites de tamaño y resolución de imágenes.
- [x] Validar la carga y eliminación real en Cloudinary.
- [x] Verificar la compatibilidad de imagen_url con el CRUD.
- [x] Completar las pruebas de integración y regresión Cloudinary.
- [ ] Implementar inicio de sesión y emisión de tokens.
- [ ] Completar autenticación y autorización de los recursos CRUD.
- [ ] Implementar autorización mediante roles y permisos.
- [ ] Gestionar la propiedad de las imágenes y sus public_id.
- [ ] Implementar limpieza controlada de imágenes huérfanas.
- [ ] Implementar eliminación de imágenes reemplazadas.
- [ ] Implementar limitación de frecuencia de cargas.
- [ ] Revisar permisos mínimos y rotación de credenciales.
- [ ] Evaluar límites acumulados para imágenes animadas.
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
| Categorías | 24 | 16 | 8 | 48 |
| Total | 149 | 58 | 31 | 238 |

Resumen de resultados:

- Pruebas ejecutadas: 238.
- Pruebas superadas: 238.
- Pruebas fallidas: 0.
- Porcentaje de éxito: 100 %.

Este balance corresponde a las etapas de fortalecimiento
de los módulos de usuarios, proveedores, productos
y categorías.

Las pruebas se clasifican según la actividad
en la que fueron ejecutadas:

- Pydantic: validación directa de los schemas.
- HTTP: pruebas de integración de los endpoints.
- Regresión: comprobación de funcionalidades existentes
  y pruebas controladas de manejo de errores.

Las pruebas controladas de IntegrityError en categorías
se incluyen dentro del grupo de regresión.

No incluye las verificaciones preliminares de herramientas,
las ejecuciones repetidas de un mismo caso ni otras
pruebas realizadas en etapas anteriores.

Los resultados corresponden al entorno de desarrollo
en el momento de ejecutar las pruebas.

El porcentaje de éxito representa las pruebas ejecutadas
y no equivale a una cobertura completa del código.

Todavía se encuentra pendiente la implementación
de una suite permanente de pruebas automatizadas.

También se encuentran pendientes las pruebas reales
de concurrencia, la revisión de registros históricos
y la limpieza controlada de los datos de prueba.

### Balance de pruebas de ampliación CRUD

| Modulo | Pydantic | HTTP | Regresion | Total |
|---|---:|---:|---:|---:|
| Consulta individual de categorías | 0 | 15 | 12 | 27 |
| Consulta individual de proveedores | 0 | 14 | 12 | 26 |
| Consulta individual de productos | 0 | 15 | 12 | 27 |
| Consulta individual de usuarios | 0 | 13 | 12 | 25 |
| Actualizacion de categorias mediante PUT | 30 | 40 | 20 | 90 |
| Actualizacion de proveedores mediante PUT | 60 | 66 | 22 | 148 |
| Actualizacion de productos mediante PUT | 90 | 80 | 30 | 200 |
| Actualizacion de usuarios mediante PUT | 50 | 65 | 25 | 140 |
| Total | 230 | 308 | 145 | 683 |

Resumen de resultados:

- Pruebas ejecutadas: 683.
- Pruebas superadas: 683.
- Pruebas fallidas: 0.
- Porcentaje de éxito: 100 %.

Este balance corresponde a la implementacion
de las consultas individuales de categorias,
proveedores, productos y usuarios por ID,
y a la actualizacion de categorias, proveedores,
productos y usuarios mediante PUT.

### Balance general acumulado

| Etapa | Pydantic | HTTP | Regresión | Total |
|---|---:|---:|---:|---:|
| Fortalecimiento de usuarios | 15 | 9 | 7 | 31 |
| Fortalecimiento de proveedores | 40 | 13 | 6 | 59 |
| Fortalecimiento de productos | 70 | 20 | 10 | 100 |
| Fortalecimiento de categorías | 24 | 16 | 8 | 48 |
| Consulta individual de categorías | 0 | 15 | 12 | 27 |
| Consulta individual de proveedores | 0 | 14 | 12 | 26 |
| Consulta individual de productos | 0 | 15 | 12 | 27 |
| Consulta individual de usuarios | 0 | 13 | 12 | 25 |
| Actualizacion de categorias mediante PUT | 30 | 40 | 20 | 90 |
| Actualizacion de proveedores mediante PUT | 60 | 66 | 22 | 148 |
| Actualizacion de productos mediante PUT | 90 | 80 | 30 | 200 |
| Actualizacion de usuarios mediante PUT | 50 | 65 | 25 | 140 |
| Total | 379 | 366 | 176 | 921 |

Resumen general:

- Pruebas ejecutadas: 921.
- Pruebas superadas: 921.
- Pruebas fallidas: 0.
- Porcentaje de éxito: 100 %.

El balance conserva separadas las etapas
de fortalecimiento y ampliación CRUD.

No se contabilizan las verificaciones preliminares
del convertidor de Flask, las comprobaciones
estructurales de rutas ni las solicitudes repetidas
fuera de los casos de prueba definidos.

Los casos de regresión que contienen varias solicitudes
se contabilizan como un único caso de prueba.

Los resultados corresponden al entorno de desarrollo
y no representan una cobertura completa del backend.

### Balance de implementación DELETE

| Actividad | Funcionales | Complementarias | Total |
|---|---:|---:|---:|
| DELETE categorías | 90 | 20 | 110 |
| DELETE proveedores | 90 | 20 | 110 |
| DELETE productos | 90 | 20 | 110 |
| DELETE usuarios | 90 | 20 | 110 |
| Regresión general DELETE | 180 | 40 | 220 |
| Total | 540 | 120 | 660 |

Las 660 verificaciones de implementación y regresión
DELETE fueron aprobadas.

### Balance consolidado de verificaciones

Corte de referencia: cierre de la actividad 12.8.2.

| Etapa | Funcionales | Complementarias | Total |
|---|---:|---:|---:|
| Cierre de PUT | 921 | 2513 | 3434 |
| Implementación y regresión DELETE | 540 | 120 | 660 |
| Validación del resumen de endpoints | 0 | 20 | 20 |
| Total | 1461 | 2653 | 4114 |

Los balances anteriores de fortalecimiento, GET y PUT
se conservan como resultados históricos.

La distribución histórica de las 140 pruebas PUT
de usuarios por tipo de prueba queda pendiente
de contrastar con su evidencia original.

Las cifras representan verificaciones registradas,
no necesariamente casos de prueba independientes
ni una medición de cobertura del código.

### Estado funcional CRUD

| Recurso | POST | GET | PUT | DELETE |
|---|---|---|---|---|
| Categorías | Sí | Sí | Sí | Sí |
| Proveedores | Sí | Sí | Sí | Sí |
| Productos | Sí | Sí | Sí | Sí |
| Usuarios | Sí | Sí | Sí | Sí |

- Recursos con CRUD completo: 4 de 4.
- Capacidades CRUD implementadas: 16 de 16.
- Rutas API distintas: 9.
- Operaciones HTTP explícitas: 21.
- GET: 8.
- POST: 5.
- PUT: 4.
- DELETE: 4.
- Endpoint adicional de almacenamiento: POST /api/imagenes.

El alcance CRUD no implica que el sistema completo
esté listo para producción.

El endpoint de imágenes requiere JWT. Permanecen pendientes
la autenticación integral, emisión de tokens, autorización,
paginación, filtros, pruebas permanentes y frontend.

### Balance de integración Cloudinary

| Actividad | Comprobaciones aprobadas |
|---|---:|
| Conexión y operaciones iniciales | 7 |
| Configuración centralizada | 13 |
| Servicio Cloudinary | 21 |
| Resource de imágenes | 12 |
| Registro del endpoint y JWT | 47 |
| Validación funcional simulada | 45 |
| Integración real Flask y Cloudinary | 20 |
| Compatibilidad con CRUD productos | 24 |
| Integración real con PostgreSQL | 37 |
| Regresión general y auditoría final | 71 |
| Total | 297 |

Se aprobaron las 297 comprobaciones del balance consolidado
de implementación Cloudinary.

El balance excluye ejecuciones preliminares fallidas
e inspecciones informativas. Incluye comprobaciones
funcionales, estructurales y de regresión.

No representa 297 casos independientes ni cobertura
completa del código.

Este balance se conserva separado del corte histórico
de 4114 verificaciones de la actividad 12.8.2.

## 11. Documentación relacionada

- [README principal](../README.md)
- [Guía de desarrollo](GUIA_DESARROLLO.md)

## 12. Integración con Cloudinary

### 12.1. Arquitectura de almacenamiento

ElectroStock utiliza Cloudinary para almacenar archivos
de imágenes y PostgreSQL para almacenar los datos
de los productos, incluyendo imagen_url.

Componentes de implementación:

- app.py: configuración centralizada de Cloudinary y JWT.
- utils/cloudinary_service.py: almacenamiento y eliminación interna.
- utils/api.py: manejo compatible de excepciones JWT.
- resources/imagenResource.py: validación y carga HTTP.
- resources/__init__.py: exportación del Resource.
- router/__init__.py: registro del endpoint.
- requirements.txt: dependencias.
- .env.copy: plantilla de configuración.

El almacenamiento de archivos y el registro de productos
son operaciones independientes. No constituyen una única
transacción distribuida.

### 12.2. Dependencias y configuración

Versiones utilizadas durante la implementación:

| Dependencia | Versión |
|---|---|
| Flask | 3.1.3 |
| Flask-RESTful | 0.3.10 |
| Flask-JWT-Extended | 4.7.4 |
| Cloudinary | 1.48.0 |
| Pillow | 13.0.0 |
| Pydantic | 2.13.4 |
| SQLAlchemy | 2.0.51 |

Variables de entorno:

| Variable | Descripción |
|---|---|
| CLOUDINARY_CLOUD_NAME | Nombre del entorno Cloudinary |
| CLOUDINARY_API_KEY | Identificador de la clave API |
| CLOUDINARY_API_SECRET | Secreto de la clave API |
| JWT_SECRET_KEY | Secreto de firma JWT |
| DATABASE_URL | Conexión de base de datos |
| DEBUG | Configuración del modo de depuración |

Ejemplo de configuración Cloudinary:

~~~dotenv
CLOUDINARY_CLOUD_NAME=tu_cloud_name
CLOUDINARY_API_KEY=tu_api_key
CLOUDINARY_API_SECRET=tu_api_secret
~~~

Los valores son marcadores ilustrativos.

Las credenciales reales deben configurarse localmente
en .env o mediante variables seguras del entorno.

El archivo .env no debe publicarse en Git.
La configuración de Cloudinary utiliza secure=True.

### 12.3. Autenticación JWT

El endpoint de imágenes utiliza jwt_required().

Cabecera requerida:

~~~text
Authorization: Bearer <TOKEN_JWT>
~~~

Los tokens de acceso tienen una duración configurada
de una hora y se reciben mediante cabeceras HTTP.

La clase ElectroStockApi permite que Flask-JWT-Extended
gestione sus excepciones sin convertirlas indebidamente
en errores HTTP 500 de Flask-RESTful.

Durante las pruebas se generaron tokens mediante
create_access_token dentro del contexto de Flask.

Todavía no existe un endpoint de inicio de sesión
ni un flujo completo de emisión de tokens para clientes.

La validación JWT no implica autorización por roles
ni control de propiedad de imágenes.

Los recursos CRUD existentes no quedan protegidos
automáticamente por incorporar JWT al endpoint de imágenes.

### 12.4. POST /api/imagenes

Almacena una imagen de producto en Cloudinary.

| Propiedad | Valor |
|---|---|
| Método | POST |
| Ruta | /api/imagenes |
| Autenticación | JWT |
| Content-Type | multipart/form-data |
| Campo requerido | imagen |
| Respuesta exitosa | HTTP 201 |

El campo imagen debe contener un archivo válido.

El identificador remoto se genera mediante UUID hexadecimal
de 32 caracteres, utilizando el prefijo:

~~~text
electrostock/productos/
~~~

El public_id no implica necesariamente una carpeta física
de Media Library en entornos Cloudinary con carpetas dinámicas.

La carga utiliza resource_type=image, overwrite=False
y unique_filename=False.

### 12.5. Validación de archivos

| Restricción | Valor |
|---|---|
| Extensiones permitidas | jpg, jpeg, png, webp |
| Tamaño máximo del archivo | 5 MiB |
| Tamaño máximo de la solicitud | 6 MiB |
| Resolución máxima validada | 20000000 píxeles |
| Archivo vacío | No permitido |
| Contenido binario inválido | No permitido |
| Extensión y contenido diferentes | No permitido |

Las extensiones se normalizan a minúsculas.

Pillow comprueba el formato real, las dimensiones,
la integridad y la decodificación de la imagen.

La resolución se comprueba mediante ancho por alto.

El límite de resolución no constituye un límite acumulado
de todos los fotogramas de imágenes animadas.

### 12.6. Respuestas HTTP

| Código | Descripción |
|---|---|
| 201 | Imagen almacenada correctamente |
| 400 | Archivo ausente, vacío, inválido o resolución excesiva |
| 401 | JWT ausente o expirado |
| 405 | Método HTTP no permitido |
| 413 | Archivo o solicitud demasiado grande |
| 415 | Content-Type diferente de multipart/form-data |
| 422 | JWT inválido |
| 502 | Error controlado de Cloudinary |

Ejemplo ilustrativo de respuesta HTTP 201:

~~~json
{
  "public_id": "electrostock/productos/0123456789abcdef0123456789abcdef",
  "imagen_url": "https://res.cloudinary.com/demo/image/upload/electrostock/productos/0123456789abcdef0123456789abcdef.png",
  "formato": "png",
  "ancho": 32,
  "alto": 32,
  "bytes": 100
}
~~~

Los valores anteriores son ilustrativos y no representan
una imagen real disponible.

Mensajes de validación implementados:

- Debe proporcionar una imagen
- Debe seleccionar un archivo
- Formato de imagen no permitido
- El archivo está vacío
- La imagen no debe superar los 5 MiB
- El contenido no coincide con la extensión
- La resolución de la imagen es demasiado grande
- El archivo no contiene una imagen válida
- El Content-Type debe ser multipart/form-data
- No se pudo almacenar la imagen

Ejemplo de error HTTP 502:

~~~json
{
  "msg": "No se pudo almacenar la imagen"
}
~~~

Los errores internos de Cloudinary no se exponen
directamente al cliente en esta respuesta controlada.

Los errores JWT y los generados por Flask pueden
presentar mensajes y estructuras diferentes.

### 12.7. Ejemplo de solicitud

Con el servidor Flask iniciado y un JWT válido disponible
en la variable TOKEN_JWT:

~~~bash
curl -X POST http://127.0.0.1:5000/api/imagenes \
  -H "Authorization: Bearer $TOKEN_JWT" \
  -F "imagen=@producto.png"
~~~

curl genera automáticamente la cabecera multipart/form-data
y su delimitador correspondiente.

No se debe incorporar el secreto JWT en el frontend
ni confundirlo con un token de acceso.

### 12.8. Integración con productos

Flujo recomendado:

1. Obtener un token válido mediante un mecanismo autorizado.
2. Seleccionar una imagen.
3. Enviar la imagen a POST /api/imagenes.
4. Obtener imagen_url de la respuesta HTTP 201.
5. Enviar imagen_url mediante POST /api/productos.
6. Consultar el producto mediante GET.

Ejemplo ilustrativo de cuerpo JSON:

~~~json
{
  "nombre": "Motor eléctrico",
  "codigo": "MOTOR-001",
  "descripcion": "Motor de prueba",
  "precio": 25.50,
  "stock": 10,
  "imagen_url": "https://res.cloudinary.com/demo/image/upload/producto.png",
  "categoria_id": 1,
  "proveedor_id": 1
}
~~~

Los identificadores y la URL deben reemplazarse
por valores válidos del entorno correspondiente.

Para actualizar la imagen se utiliza PUT /api/productos/{id}
con los campos requeridos del producto y la nueva imagen_url.

El campo imagen_url:

- Es opcional.
- Permite null.
- Admite URL HTTP o HTTPS.
- Tiene una longitud máxima de 500 caracteres.
- Se almacena como String(500) en el modelo Producto.

El método POST recibe imagen_url mediante
Producto(**data.model_dump()).

El método PUT asigna explícitamente data.imagen_url.

No se requirieron cambios en el modelo, schema,
Resource CRUD ni migraciones de productos.

El CRUD no restringe las URL exclusivamente a Cloudinary
ni comprueba que una imagen pertenezca al usuario.

### 12.9. Eliminación interna de imágenes

El servicio incorpora eliminar_imagen(public_id).

La función valida el prefijo electrostock/productos/
y un identificador hexadecimal de 32 caracteres.

La eliminación utiliza resource_type=image e invalidate=True.

La función devuelve True cuando Cloudinary confirma
el resultado ok y False para otros resultados.

No existe un endpoint DELETE /api/imagenes.

Eliminar un producto, retirar imagen_url o reemplazarla
no ejecuta automáticamente eliminar_imagen.

La propiedad, persistencia de public_id y limpieza
de archivos huérfanos requieren una etapa posterior.

### 12.10. Pruebas funcionales y regresión

Se aprobaron 297 comprobaciones consolidadas
de implementación, integración y regresión.

Consultar el desglose de la sección 10.

Las pruebas incluyeron:

- Configuración y conexión con Cloudinary.
- Simulación de almacenamiento y eliminación.
- Validación de archivos inválidos y formatos permitidos.
- Validación de JWT y métodos HTTP.
- Carga real de una imagen PNG.
- Verificación remota de metadatos.
- Eliminación y confirmación de ausencia de la imagen temporal.
- Compatibilidad con el CRUD de productos.
- Integración con PostgreSQL.
- Regresión de endpoints existentes.
- Auditoría de dependencias y archivos Git.

Las comprobaciones de esta etapa no equivalen
a una suite permanente de pruebas automatizadas.

### 12.11. Seguridad y limitaciones

La integración se encuentra validada en desarrollo.
No constituye una certificación de preparación para producción.

Permanecen pendientes:

- Inicio de sesión y emisión de tokens para clientes.
- Autenticación integral y autorización por roles.
- Control de propiedad de las imágenes.
- Persistencia y asociación segura de public_id.
- Limpieza de imágenes huérfanas.
- Gestión de imágenes reemplazadas.
- Limitación de frecuencia de solicitudes.
- Evaluación de imágenes animadas.
- Revisión de permisos mínimos de Cloudinary.
- Confirmación de rotación de credenciales expuestas.
- Suite permanente de pruebas automatizadas.
- Integración con el frontend.

Las referencias anteriores a ausencia de autenticación
en los recursos CRUD conservan su alcance histórico
y no contradicen la protección JWT del endpoint de imágenes.
