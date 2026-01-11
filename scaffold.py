from pathlib import Path

nombre_proyecto = input("Introduce el nombre del proyecto: ")
ruta_base = Path(input("Introduce la ruta base: "))
raw_archivos = input("Introduce los archivos a crear (separados por comas): ")


def clean_archivos(raw_archivos):
    new_archivos = [a.strip() for a in raw_archivos.split(",") if a.strip()]
    return new_archivos


def create_archivos(archivos):
    destino_base = ruta_base / nombre_proyecto
    destino_base.mkdir(parents=True, exist_ok=True)
    for archivo in archivos:
        if archivo.endswith("/") or archivo.endswith("\\"):
            ruta_rel = archivo.rstrip("/\\")
            destino_carpeta = destino_base/ruta_rel
            destino_carpeta.mkdir(parents=True, exist_ok=True)
            print("CARPETA:", destino_carpeta)

        else:
            ruta_rel = archivo.rstrip("/\\")
            destino_archivo = destino_base/ruta_rel
            destino_archivo.parent.mkdir(parents=True, exist_ok=True)
            destino_archivo.touch(exist_ok=True)
            print("ARCHIVO:", destino_archivo)


archivos = clean_archivos(raw_archivos)
create_archivos(archivos)
