
import os
import shutil
import argparse
from collections import Counter

parser = argparse.ArgumentParser(description="Divide dataset YOLO en 90/10 garantizando mínima desviación por clase")
parser.add_argument('--imagenes', required=True, help='Ruta a la carpeta de imágenes')
parser.add_argument('--coordenadas', required=True, help='Ruta a la carpeta de coordenadas (.txt)')

args = parser.parse_args()

imagenes_dir = args.imagenes
coordenadas_dir = args.coordenadas
imagenes_val_dir = os.path.join(os.path.dirname(imagenes_dir), 'imagenesValidacion')
coordenadas_val_dir = os.path.join(os.path.dirname(coordenadas_dir), 'coordenadasValidacion')

os.makedirs(imagenes_val_dir, exist_ok=True)
os.makedirs(coordenadas_val_dir, exist_ok=True)

total_por_clase = Counter()
instancias_por_archivo = {}

# Paso 1: Leer todos los .txt para contar instancias por clase y por archivo
for archivo in os.listdir(coordenadas_dir):
    if archivo.endswith('.txt'):
        path = os.path.join(coordenadas_dir, archivo)
        clase_contador = Counter()
        with open(path, 'r') as f:
            for linea in f:
                if linea.strip():
                    clase = linea.strip()[0]
                    clase_contador[clase] += 1
                    total_por_clase[clase] += 1
        instancias_por_archivo[archivo] = clase_contador

objetivo_val = {clase: max(1, int(round(count * 0.10))) for clase, count in total_por_clase.items()}
val_actual = Counter()

# Paso 2: Ordenar archivos por total de instancias
archivos_ordenados = sorted(instancias_por_archivo.items(), key=lambda x: sum(x[1].values()))

# Paso 3: Asignar a validación sin exceder el 120% del objetivo por clase
for archivo, clase_contador in archivos_ordenados:
    puede_agregarse = any(val_actual[clase] < objetivo_val[clase] for clase in clase_contador)
    if puede_agregarse:
        excede = any(val_actual[clase] + count > objetivo_val[clase] * 1.2
                     for clase, count in clase_contador.items())
        if not excede:
            for clase, count in clase_contador.items():
                val_actual[clase] += count

            base = os.path.splitext(archivo)[0]
            img_jpg = os.path.join(imagenes_dir, base + '.jpg')
            img_png = os.path.join(imagenes_dir, base + '.png')
            txt_path = os.path.join(coordenadas_dir, archivo)

            if os.path.exists(img_jpg):
                shutil.move(img_jpg, os.path.join(imagenes_val_dir, base + '.jpg'))
            elif os.path.exists(img_png):
                shutil.move(img_png, os.path.join(imagenes_val_dir, base + '.png'))

            shutil.move(txt_path, os.path.join(coordenadas_val_dir, archivo))

# Paso 4: Verificar conteo real en validación
val_recuento_final = Counter()
for archivo in os.listdir(coordenadas_val_dir):
    if archivo.endswith('.txt'):
        path = os.path.join(coordenadas_val_dir, archivo)
        with open(path, 'r') as f:
            for linea in f:
                if linea.strip():
                    clase = linea.strip()[0]
                    val_recuento_final[clase] += 1

# Paso 5: Mostrar resumen final
print("\nResumen final por clase:")
print(f"{'Clase':<6} {'Objetivo':<8} {'Real':<6} {'% Desvío':<10}")
for clase in sorted(objetivo_val):
    objetivo = objetivo_val[clase]
    real = val_recuento_final.get(clase, 0)
    desviacion = ((real - objetivo) / objetivo) * 100
    print(f"{clase:<6} {objetivo:<8} {real:<6} {desviacion:+.2f}%")
