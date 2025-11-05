import os
import sys
from collections import defaultdict

def contar_clases_en_txt(directorio):
    conteo_clases = defaultdict(int)
    total_archivos_txt = 0

    for archivo in os.listdir(directorio):
        if archivo.endswith(".txt"):
            total_archivos_txt += 1
            ruta_completa = os.path.join(directorio, archivo)
            with open(ruta_completa, 'r', encoding='utf-8') as f:
                for linea in f:
                    partes = linea.strip().split()
                    if partes:
                        clase = partes[0]
                        if clase == "-1":
                            print(f"[LOG] Clase -1 encontrada en archivo: {archivo}")
                        conteo_clases[clase] += 1

    print(f"\nTotal de archivos .txt: {total_archivos_txt}")
    print("Conteo por clase:")
    for clase in sorted(conteo_clases, key=lambda x: float(x)):
        total = conteo_clases[clase]
        train = int(total * 0.9)
        val = total - train
        print(f"Clase {clase}: {total} elementos | {train} para Train | {val} para Validation")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python script.py /ruta/a/la/carpeta")
        sys.exit(1)

    carpeta = sys.argv[1]
    if not os.path.isdir(carpeta):
        print(f"Error: {carpeta} no es un directorio válido.")
        sys.exit(1)

    contar_clases_en_txt(carpeta)
