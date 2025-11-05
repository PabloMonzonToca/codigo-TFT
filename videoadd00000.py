import os
import sys

# --- inicio de los cambios ---
if len(sys.argv) < 2:
    print(f"Uso: {sys.argv[0]} <ruta_carpeta>")
    sys.exit(1)

carpeta = sys.argv[1]
# --- fin de los cambios ---

# Extensiones de video que quieres incluir (puedes añadir más si quieres)
extensiones_video = ('.mp4', '.mov', '.avi', '.mkv')

for nombre_archivo in os.listdir(carpeta):
    ruta_completa = os.path.join(carpeta, nombre_archivo)

    # Solo procesar archivos, no carpetas
    if os.path.isfile(ruta_completa) and nombre_archivo.lower().endswith(extensiones_video):
        nombre, extension = os.path.splitext(nombre_archivo)
        nuevo_nombre = f"{nombre}_00000{extension}"
        nueva_ruta = os.path.join(carpeta, nuevo_nombre)

        # Renombrar el archivo
        os.rename(ruta_completa, nueva_ruta)
        print(f"Renombrado: {nombre_archivo} -> {nuevo_nombre}")
