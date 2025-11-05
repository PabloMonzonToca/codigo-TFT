import os
import sys

def limpiar_imagenes(carpeta_imagenes, carpeta_txt):
    if not os.path.isdir(carpeta_imagenes) or not os.path.isdir(carpeta_txt):
        print("Ambas rutas deben ser carpetas válidas.")
        return

    # Recorremos cada archivo en la carpeta de imágenes
    for nombre_archivo in os.listdir(carpeta_imagenes):
        nombre_sin_extension, extension = os.path.splitext(nombre_archivo)

        # Solo considerar imágenes con extensión .jpg
        if extension.lower() == ".jpg":
            txt_equivalente = f"{nombre_sin_extension}.txt"
            ruta_txt = os.path.join(carpeta_txt, txt_equivalente)

            # Si el archivo .txt correspondiente no existe, eliminamos la imagen
            if not os.path.exists(ruta_txt):
                ruta_imagen = os.path.join(carpeta_imagenes, nombre_archivo)
                os.remove(ruta_imagen)
                print(f"Imagen eliminada: {ruta_imagen}")

    print("Proceso completado. Ambas carpetas deben tener el mismo número de elementos correspondientes.")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python script.py <carpeta_imagenes> <carpeta_txt>")
    else:
        carpeta_imagenes = sys.argv[1]
        carpeta_txt = sys.argv[2]
        limpiar_imagenes(carpeta_imagenes, carpeta_txt)
