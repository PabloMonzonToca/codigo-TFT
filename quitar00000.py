import os
import argparse

def renombrar_archivos(directorio):
    for nombre_archivo in os.listdir(directorio):
        ruta_completa = os.path.join(directorio, nombre_archivo)

        # Verifica si es un archivo
        if os.path.isfile(ruta_completa):
            nombre, extension = os.path.splitext(nombre_archivo)

            # Verifica si termina exactamente en "_00000"
            if nombre.endswith("_00000"):
                nuevo_nombre = nombre[:-6] + extension
                nueva_ruta = os.path.join(directorio, nuevo_nombre)

                print(f"Renombrando: {nombre_archivo} -> {nuevo_nombre}")
                os.rename(ruta_completa, nueva_ruta)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Renombra archivos terminados en '_00000' quitando ese sufijo."
    )
    parser.add_argument(
        "directorio",
        help="Ruta de la carpeta cuyos archivos desea renombrar"
    )
    args = parser.parse_args()
    renombrar_archivos(args.directorio)
