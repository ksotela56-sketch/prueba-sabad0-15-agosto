# Finanzas Personales

Aplicación web sencilla para llevar el control de ingresos y gastos personales.
Construida con **Flask** siguiendo el patrón **MVC**, sin base de datos: los
datos se guardan en un archivo JSON local.

## Estructura del proyecto

```
app/
  models/       -> Transaccion y lógica de lectura/escritura del JSON
  controllers/  -> rutas y lógica de negocio (CRUD)
  views/        -> templates HTML (Jinja2)
  static/       -> CSS
app.py          -> punto de entrada, arma la app Flask
data/
  transacciones.json -> almacenamiento de datos (se crea automáticamente)
pyproject.toml  -> dependencias gestionadas con uv
```

## Requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) instalado

## Instalación

Clona el repositorio e instala las dependencias con uv:

```bash
uv sync
```

Esto crea el entorno virtual (`.venv`) e instala Flask automáticamente a
partir de `pyproject.toml` / `uv.lock`.

## Cómo correr el proyecto

```bash
uv run app.py
```

La aplicación quedará disponible en `http://127.0.0.1:5000`.

También puedes usar el CLI de Flask:

```bash
uv run flask --app app.py run --debug
```

## Funcionalidad

- **Crear** una transacción (ingreso o gasto) con monto, categoría,
  descripción y fecha.
- **Listar** todas las transacciones junto con el balance total
  (ingresos - gastos).
- **Editar** una transacción existente.
- **Eliminar** una transacción.
- **Filtrar** el listado por tipo (ingreso / gasto).

## Datos

Los datos se guardan en `data/transacciones.json`. El archivo se crea
automáticamente la primera vez que se ejecuta la aplicación si no existe.
No se usa base de datos ni ORM.
