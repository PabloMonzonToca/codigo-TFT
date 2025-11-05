import os
import sys
import argparse
import numpy as np
from PIL import Image, ImageDraw

# Coordenadas geográficas del rectángulo del mapa
LAT_MIN = 28.140043  # sur
LAT_MAX = 28.144596  # norte
LON_MIN = -15.439551  # oeste
LON_MAX = -15.431048  # este

# Ejemplo de segmentos de trayecto (AB, BC, CD) definidos en el código
# Cada tupla es (lat_inicio, lon_inicio, lat_fin, lon_fin)
SEGMENTS = [
    # (28.140138, -15.436255, 28.140403, -15.438679),  # Trayecto A→B
    # (28.140403, -15.438679, 28.141735, -15.437736),  # Trayecto B→C
    # (28.141735, -15.437736, 28.143067, -15.436793),  # Trayecto C→D
    # (28.143067, -15.436793, 28.144156, -15.435424),  # Trayecto D→E
    (28.144156, -15.435424, 28.144064, -15.432895),  # Trayecto E→F

]

# Mapa de colores RGBA para cada clase
CLASS_COLORS = {
    0: (128, 128, 128, 0),   # gris
    1: (255, 255, 0, 0),   # amarillo
    2: (255, 0, 0, 0),   # rojo
    3: (143, 92, 0, 0),   # marrón
    4: (65, 0, 107, 0),   # lila oscuro
    5: (0, 255, 255, 0),   # azul
    6: (0, 255, 0, 255),   # verde oliva
}

# CLASS_COLORS = {
    # 0: (128, 128, 128, 255),   # gris
    # 1: (255, 255, 0, 255),   # amarillo
    # 2: (255, 0, 0, 255),   # rojo
    # 3: (143, 92, 0, 255),   # marrón
    # 4: (65, 0, 107, 255),   # lila oscuro
    # 5: (0, 255, 255, 255),   # azul
    # 6: (0, 255, 0, 255),   # verde oliva
# }

# Nombres de las clases
CLASS_NAMES = {
    0: 'sargo picudo',
    1: 'salema',
    2: 'vieja',
    3: 'sargo breado',
    4: 'fula negra',
    5: 'pejeverde',
    6: 'seifía'
}

# Diámetro del círculo en píxeles
DIAMETER = 50

def geo_to_pixel(lat, lon, width, height):
    # Normaliza lon/lat al rango de píxeles de la imagen
    x = (lon - LON_MIN) / (LON_MAX - LON_MIN) * width
    y = (LAT_MAX - lat) / (LAT_MAX - LAT_MIN) * height
    return int(x), int(y)

def interpolate_geo(frame, max_frame, segments):
    # Interpola la posición geográfica según múltiples segmentos
    t_global = frame / float(max_frame)
    m = len(segments)
    seg_idx = min(int(t_global * m), m - 1)
    local_t = (t_global * m) - seg_idx
    lat_a, lon_a, lat_b, lon_b = segments[seg_idx]
    lat = lat_a + (lat_b - lat_a) * local_t
    lon = lon_a + (lon_b - lon_a) * local_t
    return lat, lon

def parse_all_detections(txt_folder):
    # Devuelve una lista de tuplas (frame, clase) para cada detección en todos los archivos
    detections = []
    for fname in sorted(os.listdir(txt_folder)):
        if not fname.lower().endswith('.txt'):
            continue
        base_name = os.path.splitext(fname)[0]
        parts = base_name.split('_')
        # Esperamos nombres como fecha_hora_frame.txt
        try:
            frame = int(parts[-1])
        except (ValueError, IndexError):
            print(f"Nombre de archivo inesperado, se omite: {fname}")
            continue
        path = os.path.join(txt_folder, fname)
        with open(path, 'r') as f:
            for line in f:
                parts_line = line.strip().split()
                if len(parts_line) < 2:
                    continue
                try:
                    cls = int(parts_line[0])
                except ValueError:
                    continue
                # change here the class
                if cls == 6:
                    print(f"Frame {frame}, Clase {cls}")
                    detections.append((frame, cls))
    return detections

def main():
    parser = argparse.ArgumentParser(description="Mapa de calor de peces pintando cada aparición individual.")
    parser.add_argument('txt_folder', help='Carpeta con .txt de YOLO track labels')
    parser.add_argument('map_image', help='Imagen de fondo (png/jpg)')
    parser.add_argument('--output', '-o', default='heatmap_all.png', help='Archivo de salida')
    args = parser.parse_args()

    if not os.path.isdir(args.txt_folder) or not os.path.isfile(args.map_image):
        print("Ruta de carpeta o imagen no válidas.")
        sys.exit(1)

    detections = parse_all_detections(args.txt_folder)
    if not detections:
        print("No se encontraron detecciones.")
        sys.exit(1)

    # Cargar imagen y crear overlay
    base = Image.open(args.map_image).convert('RGBA')
    w, h = base.size
    overlay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    max_frame = max(frame for frame, _ in detections)
    r = DIAMETER // 2

    for frame, cls in detections:
        lat, lon = interpolate_geo(frame, max_frame, SEGMENTS)
        x, y = geo_to_pixel(lat, lon, w, h)
        if 0 <= x < w and 0 <= y < h and cls in CLASS_COLORS:
            print(f"Dibujando clase {cls} en ({x}, {y})")
            draw.ellipse([x-r, y-r, x+r, y+r], fill=CLASS_COLORS[cls])

    result = Image.alpha_composite(base, overlay)
    result.save(args.output)
    print(f"Mapa guardado en {args.output}")

if __name__ == '__main__':
    main()
