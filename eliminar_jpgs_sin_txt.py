import os
import sys

def eliminar_imagenes_sin_txt(carpeta_jpg, carpeta_txt):
    for archivo in os.listdir(carpeta_jpg):
        if archivo.lower().endswith('.jpg'):
            nombre_base = os.path.splitext(archivo)[0]
            txt_path = os.path.join(carpeta_txt, f"{nombre_base}.txt")

            if not os.path.exists(txt_path):
                jpg_path = os.path.join(carpeta_jpg, archivo)
                try:
                    os.remove(jpg_path)
                    print(f"Eliminado: {jpg_path}")
                except Exception as e:
                    print(f"Error eliminando {jpg_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python script.py <carpeta_con_jpgs> <carpeta_con_txts>")
        sys.exit(1)

    carpeta_jpg = sys.argv[1]
    carpeta_txt = sys.argv[2]

    eliminar_imagenes_sin_txt(carpeta_jpg, carpeta_txt)
