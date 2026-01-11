# Generador de estructura de proyecto (Python)

Script interactivo en Python para crear rápidamente una **estructura inicial de proyecto** (carpetas y archivos vacíos) a partir de una **lista de rutas separadas por comas**.

## Qué hace

Al ejecutar el script, te pedirá:

1) **Nombre del proyecto**
2) **Ruta base** donde crear la carpeta del proyecto
3) **Lista de rutas** a crear dentro del proyecto (separadas por comas)

Luego:

- Crea la carpeta del proyecto: `<ruta_base>/<nombre_proyecto>`
- Interpreta cada ruta:
  - **Carpeta** si termina en `/` o `\`
  - **Archivo** si no termina en `/` ni `\`
- Para archivos con subcarpetas (ej. `src/utils/helpers.py`), crea automáticamente las **carpetas padre**.
- Imprime por pantalla cada elemento creado/asegurado:
  - `CARPETA: <ruta>`
  - `ARCHIVO: <ruta>`

## Formato de entrada (lista por comas)

- Pegas todo en una sola línea, separado por comas.
- Las rutas son **relativas al proyecto**.
- Puedes incluir rutas anidadas con `/` (funciona también en Windows porque el script usa `pathlib`).

Ejemplo válido:

```txt
main.py, parsing.py, tests/, fixture/sample_1.html, src/, src/utils/helpers.py
```

## Ejemplo de uso

Ejecuta:

```bash
python scaffold.py
```

Ejemplo de sesión:

- Nombre del proyecto: `mi_proyecto`
- Ruta base: `C:\dev`
- Rutas: `main.py, src/, src/utils/helpers.py, out/`

Resultado esperado (estructura):

```txt
C:\dev\mi_proyecto\
  main.py
  src\
    utils\
      helpers.py
  out\
```

## Comportamiento con archivos existentes (IMPORTANTE)

Actualmente el script crea archivos con:

```python
Path.touch(exist_ok=True)
```

Esto significa:

- Si el archivo **no existe**, se crea vacío.
- Si el archivo **ya existe**, **no falla**.
- Puede actualizar la **fecha de modificación (mtime)** del archivo existente (comportamiento típico de `touch`).

Si quieres evitar tocar archivos existentes y que no cambie el timestamp, se puede cambiar a:

- comprobar `exists()` y saltar, o
- crear con modo exclusivo `open("x")`.

## Requisitos

- Python 3.10+
- Sin dependencias externas

## Roadmap (mejoras futuras)

- No modificar archivos existentes (ni timestamps): “skip” + aviso.
- Modo `dry-run` (simular sin crear nada).
- CLI con `argparse` para modo no interactivo (pasar parámetros por flags).
- Soporte opcional para comentarios/placeholders.

