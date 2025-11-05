import os
import sys
from collections import defaultdict

def obtener_ids_maximos(ruta_carpeta):
    ids_maximos = defaultdict(int)

    for nombre_archivo in os.listdir(ruta_carpeta):
        if nombre_archivo.endswith('.txt'):
            ruta_archivo = os.path.join(ruta_carpeta, nombre_archivo)
            with open(ruta_archivo, 'r') as archivo:
                for linea in archivo:
                    partes = linea.strip().split()
                    if len(partes) != 6:
                        continue  # Saltar líneas mal formateadas
                    clase = int(partes[0])
                    id_elemento = int(partes[5])
                    ids_maximos[clase] = max(ids_maximos[clase], id_elemento)

    return ids_maximos

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python script.py <ruta_a_la_carpeta>")
        sys.exit(1)

    ruta = sys.argv[1]

    if not os.path.isdir(ruta):
        print(f"Error: la ruta '{ruta}' no es una carpeta válida.")
        sys.exit(1)

    resultado = obtener_ids_maximos(ruta)

    for clase, max_id in sorted(resultado.items()):
        print(f'Clase {clase}: {max_id} elementos')
