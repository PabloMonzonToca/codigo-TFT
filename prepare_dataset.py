import os
import shutil
import random

def crear_estructura_directorios(base_dir):
    rutas = [
        os.path.join(base_dir, "train/images"),
        os.path.join(base_dir, "train/labels"),
        os.path.join(base_dir, "val/images"),
        os.path.join(base_dir, "val/labels"),
    ]
    for ruta in rutas:
        os.makedirs(ruta, exist_ok=True)

def mover_datos(imagenes_dir, coordenadas_dir, dataset_dir, ratio_entrenamiento=0.7):
    crear_estructura_directorios(dataset_dir)
    # Obtener archivos válidos con el mismo nombre base
    imagenes = [f for f in os.listdir(imagenes_dir) if f.endswith('.jpg')]
    datos_validos = []
    
    for img in imagenes:
        nombre_base = os.path.splitext(img)[0]
        txt_path = os.path.join(coordenadas_dir, nombre_base + '.txt')
        if os.path.isfile(txt_path):
            datos_validos.append(nombre_base)

    # Mezclar aleatoriamente
    random.shuffle(datos_validos)

    # Dividir en train y val
    total = len(datos_validos)
    corte = int(total * ratio_entrenamiento)
    train = datos_validos[:corte]
    val = datos_validos[corte:]

    # Función para copiar archivos
    def copiar_archivos(lista, tipo):
        for nombre in lista:
            shutil.copy(
                os.path.join(imagenes_dir, nombre + '.jpg'),
                os.path.join(dataset_dir, tipo, 'images', nombre + '.jpg')
            )
            shutil.copy(
                os.path.join(coordenadas_dir, nombre + '.txt'),
                os.path.join(dataset_dir, tipo, 'labels', nombre + '.txt')
            )

    copiar_archivos(train, 'train')
    copiar_archivos(val, 'val')
    print(f"{len(train)} pares en train, {len(val)} pares en val.")

# Ejemplo de uso:
# mover_datos('carpeta_imagenes', 'carpeta_txts', 'dataset77')
if __name__ == "__main__":
    imagenes_dir = './prueba yolo 77/images77'
    coordenadas_dir = './prueba yolo 77/coordenadas77'
    dataset_dir = './prueba yolo 77/dataset77/'
    
    mover_datos(imagenes_dir, coordenadas_dir, dataset_dir)