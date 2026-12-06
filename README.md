# Análisis y Diseño de Sistemas 1

**Escuela de Vacaciones — diciembre de 2026**
**Universidad de San Carlos de Guatemala**

- **Estudiante:** Michael Cristian Itzep Ixcayau
- **Carnet:** 201610975

## Descripción del proyecto

Proyecto de la Hoja de Trabajo 1 para desarrollar una API REST que presenta los datos del estudiante y su álbum favorito.

## Tecnologías

- Python
- Flask 3.1.3

## Instalación de dependencias

Desde la raíz del repositorio, en PowerShell. Si el entorno virtual todavía no existe, créalo primero:

```powershell
python -m venv .venv
```

Instala las dependencias dentro del entorno virtual:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Ejecución

Inicia la API desde la raíz del repositorio utilizando el entorno virtual:

```powershell
.\.venv\Scripts\python.exe app.py
```

El servidor se ejecuta en `http://127.0.0.1:5000`.

## Endpoint `GET /api/favorito`

Devuelve el nombre, carnet y álbum favorito del estudiante. La respuesta exitosa utiliza el código HTTP `200`:

```json
{
  "nombre": "Michael Cristian Itzep Ixcayau",
  "carnet": "201610975",
  "album": "Thriller - Michael Jackson (1982)"
}
```

## Versiones

### 1.0.1 (lista para publicación)

Hotfix listo para publicarse, que reemplaza la propiedad `cancion` por `album` en la respuesta de `GET /api/favorito`.

### 1.0.0 (tag `v1.0.0`)

Versión inicial de la API REST. La respuesta del endpoint incluía la propiedad `cancion` con el valor `Beat It - Michael Jackson`.
