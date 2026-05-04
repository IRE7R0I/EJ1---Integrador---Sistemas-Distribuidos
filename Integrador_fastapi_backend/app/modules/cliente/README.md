# Módulo `cliente`

Este módulo implementa la lógica completa del dominio `cliente` usando FastAPI y Pydantic.

## Estructura de archivos

- `routers.py`: define los endpoints HTTP para el recurso `cliente`.
- `services.py`: contiene la lógica de negocio y la manipulación de datos en memoria.
- `schemas.py`: define los modelos Pydantic para validación y serialización.

## Funcionalidades disponibles

### Endpoints

- `POST /clientes/`
  - Crea un nuevo cliente.
  - Recibe un body con los campos `nombre`, `apellido`, `dni` y `email`.
  - Valida la estructura y los datos usando `ValidarCliente`.
  - Devuelve `ClienteVisibleServidor` con `id`, `nombre` y `email`.

- `GET /clientes/`
  - Lista los clientes existentes.
  - Permite paginar con `skip` y `limit`.
  - Permite filtrar por query param `nombre` para buscar coincidencias en `nombre` o `apellido`.
  - Ejemplo: `/clientes/?nombre=ivan`.

- `GET /clientes/{id}`
  - Devuelve los datos de un cliente por su `id`.
  - Lanza `404` si el cliente no existe.

- `PUT /clientes/{id}`
  - Actualiza un cliente existente.
  - Recibe un body con `ValidarCliente` completo.
  - Valida unicidad de `email` y `dni` antes de aplicar la actualización.
  - Devuelve el cliente actualizado.

- `DELETE /clientes/{id}`
  - Elimina un cliente por `id`.
  - Devuelve un mensaje de confirmación.

## Validaciones y lógica de negocio

### Validaciones en `schemas.py`

- `ValidarCliente`
  - `nombre` y `apellido` son strings obligatorios con longitud mínima `2`.
  - `dni` es un entero mayor a `0` y se valida como tipo estricto (`strict=True`).
  - `email` usa `EmailStr`, por lo que se valida automáticamente el formato de correo.
  - `field_validator` normaliza `nombre` y `apellido`, elimina espacios extra y asegura que no queden vacíos.

- `ClienteVisibleServidor`
  - Devuelve los campos públicos que se exponen al cliente de la API.

### Lógica en `services.py`

- `crear`
  - Verifica que el `email` y el `dni` no estén registrados previamente.
  - Si hay duplicados, lanza un `ValueError` para devolver un `400`.
  - Asigna un `id` incremental y guarda el cliente en memoria.

- `obtener_todos`
  - Aplica paginación con `skip` y `limit`.
  - Si se envía `nombre`, filtra por coincidencia parcial en `nombre` o `apellido`.

- `actualizar_datos_cliente`
  - Verifica unicidad de `email` y `dni` excluyendo el propio registro que se actualiza.
  - Actualiza el cliente en la lista en memoria.

- `eliminar_usuario`
  - Elimina un cliente por `id` y devuelve si la eliminación fue exitosa.

## Cómo cumple con los 4 puntos

1. `Crear la estructura de archivos para el nuevo dominio: router.py service.py y schemas.py dentro de su propia carpeta`
   - Sí: el módulo `cliente/` tiene `routers.py`, `services.py` y `schemas.py`.

2. `Agregar parámetros de query (?nombre=&precio_min=) para permitir búsquedas y filtrados flexibles sobre los recursos.`
   - Sí: el endpoint `GET /clientes/` incluye `nombre` como query param para buscar por nombre o apellido.
   - No se usa `precio_min` porque no corresponde al dominio `cliente`.

3. `Incorporar lógica en la capa de service: validaciones de stock, cálculos de descuento, reglas de acceso, etc.`
   - Sí: `services.py` tiene reglas de negocio para evitar duplicados, filtrar resultados y actualizar datos correctamente.
   - Se modela la capa de lógica de negocio en el servicio, separada de la capa de enrutamiento.

4. `Definir modelos Pydantic con restricciones (Field, validator, tipos estrictos) para garantizar la integridad de los datos recibidos.`
   - Sí: `schemas.py` usa `Field(...)`, `EmailStr`, `strict=True`, `min_length`, y validadores para normalizar y restringir los datos.

## Ejemplo rápido de uso

- Crear cliente
  ```http
  POST /clientes/
  {
    "nombre": "Ivan",
    "apellido": "Gomez",
    "dni": 40000000,
    "email": "ivangomez@example.com"
  }
  ```

- Listar clientes con filtro
  ```http
  GET /clientes/?nombre=ivan
  ```

- Actualizar cliente
  ```http
  PUT /clientes/1
  {
    "nombre": "Iván",
    "apellido": "Gomez",
    "dni": 40000000,
    "email": "ivan.gomez@example.com"
  }
  ```

- Eliminar cliente
  ```http
  DELETE /clientes/1
  ```
