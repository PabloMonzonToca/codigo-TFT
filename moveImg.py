import os
import shutil
import sys

# Extensiones de imagen comunes
IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp')

def mover_imagenes(origen, destino):
    if not os.path.exists(origen):
        print(f"Error: la carpeta origen '{origen}' no existe.")
        return
    if not os.path.exists(destino):
        os.makedirs(destino)

    for raiz, _, archivos in os.walk(origen):
        for archivo in archivos:
            if archivo.lower().endswith(IMAGE_EXTENSIONS):
                ruta_origen = os.path.join(raiz, archivo)
                ruta_destino = os.path.join(destino, archivo)

                # Evitar sobrescribir archivos duplicados
                contador = 1
                nombre_base, extension = os.path.splitext(archivo)
                while os.path.exists(ruta_destino):
                    ruta_destino = os.path.join(destino, f"{nombre_base}_{contador}{extension}")
                    contador += 1

                shutil.move(ruta_origen, ruta_destino)
                print(f"Movido: {ruta_origen} -> {ruta_destino}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python mover_imagenes.py <carpeta_origen> <carpeta_destino>")
        sys.exit(1)

    carpeta_origen = sys.argv[1]
    carpeta_destino = sys.argv[2]
    mover_imagenes(carpeta_origen, carpeta_destino)
