import os

def limpiar_imagenes_sin_txt(carpeta_imagenes, carpeta_txts):
    # Listar archivos en ambas carpetas
    imagenes = [f for f in os.listdir(carpeta_imagenes) if f.lower().endswith('.jpg')]
    txts = set(f[:-4] for f in os.listdir(carpeta_txts) if f.lower().endswith('.txt'))

    for imagen in imagenes:
        nombre_base = imagen[:-4]  # Quita la extensión .jpg
        if nombre_base not in txts:
            # El archivo de texto correspondiente no existe, se borra la imagen
            ruta_imagen = os.path.join(carpeta_imagenes, imagen)
            try:
                os.remove(ruta_imagen)
                print(f"Borrada imagen sin pareja: {imagen}")
            except Exception as e:
                print(f"Error al borrar {imagen}: {e}")
        else:
            print(f"Pareja encontrada: {imagen} <-> {nombre_base}.txt")

# Ejemplo de uso
carpeta_imagenes = "./prueba yolo 77/images77/"
carpeta_txts = "./prueba yolo 77/coordenadas77/"
limpiar_imagenes_sin_txt(carpeta_imagenes, carpeta_txts)
