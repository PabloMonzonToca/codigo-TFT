import os
import sys
import glob

def cargar_ids(ruta_ids):
    with open(ruta_ids, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def filtrar_lineas(path_archivo):
    with open(path_archivo, 'r') as f:
        lineas = f.readlines()

    lineas_filtradas = [line for line in lineas if not line.strip().startswith('1 ')]

    if lineas_filtradas:
        with open(path_archivo, 'w') as f:
            f.writelines(lineas_filtradas)
    else:
        os.remove(path_archivo)
        print(f"Archivo eliminado por quedar vacío: {path_archivo}")

def procesar_archivos(ruta_ids, carpeta_objetivo):
    ids = cargar_ids(ruta_ids)

    for id_base in ids:
        patron = os.path.join(carpeta_objetivo, f"{id_base}_*.txt")
        archivos = glob.glob(patron)

        for archivo in archivos:
            try:
                filtrar_lineas(archivo)
            except Exception as e:
                print(f"Error procesando {archivo}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python script.py <ruta_archivo_ids.txt> <carpeta_con_txts>")
        sys.exit(1)

    ruta_ids = sys.argv[1]
    carpeta_objetivo = sys.argv[2]

    procesar_archivos(ruta_ids, carpeta_objetivo)
