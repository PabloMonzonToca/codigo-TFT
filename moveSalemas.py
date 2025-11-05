import os
import sys
import shutil
import glob

def mover_archivos(origen, patron, destino):
    # Asegurarse de que el destino exista
    if not os.path.exists(destino):
        os.makedirs(destino)

    # Construir la ruta completa de búsqueda
    ruta_busqueda = os.path.join(origen, patron)
    archivos = glob.glob(ruta_busqueda)

    if not archivos:
        print("No se encontraron archivos que coincidan con el patrón.")
        return

    for archivo in archivos:
        try:
            nombre_archivo = os.path.basename(archivo)
            destino_final = os.path.join(destino, nombre_archivo)
            shutil.move(archivo, destino_final)
            print(f"Movido: {nombre_archivo}")
        except Exception as e:
            print(f"Error al mover {archivo}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Uso: python mover_archivos.py <carpeta_origen> <patron_archivo> <carpeta_destino>")
        print('Ejemplo: python mover_archivos.py "C:\\origen" "00003_02600_*.txt" "C:\\destino"')
        sys.exit(1)

    carpeta_origen = sys.argv[1]
    patron = sys.argv[2]
    carpeta_destino = sys.argv[3]

    mover_archivos(carpeta_origen, patron, carpeta_destino)
