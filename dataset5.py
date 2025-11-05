import os
import shutil
import argparse

def copiar_archivos_final_0(origen, destino):
    # Estructura a replicar
    subdirs = ['train/images', 'train/labels', 'val/images', 'val/labels']

    # Crear directorios destino
    for subdir in subdirs:
        os.makedirs(os.path.join(destino, subdir), exist_ok=True)

    # Recorrer los subdirectorios
    for subdir in subdirs:
        origen_dir = os.path.join(origen, subdir)
        destino_dir = os.path.join(destino, subdir)

        if not os.path.exists(origen_dir):
            continue

        for archivo in os.listdir(origen_dir):
            nombre, ext = os.path.splitext(archivo)
            if (nombre.endswith('0') or nombre.endswith('5')) and ext.lower() in ['.jpg', '.txt']:
                shutil.copy2(os.path.join(origen_dir, archivo), os.path.join(destino_dir, archivo))

    # Copiar data.yaml si existe
    data_yaml_path = os.path.join(origen, 'data.yaml')
    if os.path.exists(data_yaml_path):
        shutil.copy2(data_yaml_path, os.path.join(destino, 'data.yaml'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Copiar dataset filtrado por archivos que terminan en 0.')
    parser.add_argument('--origen', required=True, help='Ruta del dataset original')
    parser.add_argument('--destino', required=True, help='Ruta del nuevo dataset')

    args = parser.parse_args()
    copiar_archivos_final_0(args.origen, args.destino)
