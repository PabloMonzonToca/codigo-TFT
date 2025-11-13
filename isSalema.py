import os
import sys
import logging

# Configurar el logging
logging.basicConfig(level=logging.INFO, format='%(message)s')

def analizar_ficheros_txt(directorio):
    if not os.path.isdir(directorio):
        logging.error(f"El directorio '{directorio}' no existe o no es válido.")
        return

    for nombre_fichero in os.listdir(directorio):
        if nombre_fichero.endswith('_00000.txt'):
            ruta_completa = os.path.join(directorio, nombre_fichero)
            try:
                with open(ruta_completa, 'r') as f:
                    for linea in f:
                        elementos = linea.strip().split()
                        if elementos and elementos[0] == '1':
                            logging.info(f"Hay una o más salemas en el fichero {nombre_fichero}")
                            break  # Ya encontramos una clase 1, no es necesario seguir
            except Exception as e:
                logging.error(f"No se pudo leer el fichero {nombre_fichero}: {e}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Uso: python isSalema.py <directorio_con_txt>")
        sys.exit(1)
    
    carpeta = sys.argv[1]
    analizar_ficheros_txt(carpeta)
