import os

def pad_nombre_archivos(carpeta):
    for nombre_archivo in os.listdir(carpeta):
        ruta_original = os.path.join(carpeta, nombre_archivo)

        if not os.path.isfile(ruta_original):
            continue  # Ignora subdirectorios u otros tipos de archivos

        nombre, extension = os.path.splitext(nombre_archivo)
        partes = nombre.split("_")

        if all(parte.isdigit() for parte in partes):
            partes_padded = [parte.zfill(5) for parte in partes]
            nuevo_nombre = "_".join(partes_padded) + extension
            ruta_nueva = os.path.join(carpeta, nuevo_nombre)

            if ruta_nueva != ruta_original:
                os.rename(ruta_original, ruta_nueva)
                print(f"Renombrado: {nombre_archivo} -> {nuevo_nombre}")
        else:
            print(f"Ignorado (formato inesperado): {nombre_archivo}")

# Ejemplo de uso
carpeta = "./prueba yolo 77/images77"
pad_nombre_archivos(carpeta)
