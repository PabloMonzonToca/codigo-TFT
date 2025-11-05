# prepareComandSalemas.py

import re
import subprocess
import sys
import os

# Obtener el nombre del archivo desde la línea de comandos
if len(sys.argv) < 2:
    print("Uso: python prepareComandSalemas.py <archivo.txt>")
    sys.exit(1)

input_file = sys.argv[1]

# Validar si el archivo existe
if not os.path.isfile(input_file):
    print(f"Archivo no encontrado: {input_file}")
    sys.exit(1)

# Procesar el archivo línea por línea
with open(input_file, 'r', encoding='utf-8') as f:
    for linea in f:
        match = re.search(r'(\d{5}_\d{5})', linea)
        if match:
            base_name = match.group(1)
            comando = [
                'python',
                '.\\samurai\\labelimgprueba\\moveSalemas.py',
                '.\\Datatest\\test\\images\\',
                f'{base_name}_*.jpg',
                f'.\\salemas\\test\\{base_name}\\'
            ]
            print(f"Ejecutando: {' '.join(comando)}")
            subprocess.run(' '.join(comando), shell=True)
