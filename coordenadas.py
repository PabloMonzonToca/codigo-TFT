import os
import xml.etree.ElementTree as ET
import argparse
import subprocess

def main():
    parser = argparse.ArgumentParser(
        description="Extrae coordenadas de un XML y genera .txt por clase"
    )
    parser.add_argument(
        "--xml_file_path",
        type=str,
        required=True,
        help="Ruta al archivo XML de entrada"
    )
    parser.add_argument(
        "--video_path",
        type=str,
        required=True,
        help="Ruta al archivo de vídeo de entrada"
    )
    args = parser.parse_args()
    xml_file = args.xml_file_path
    video_path = args.video_path

    # Mapeo de clases a IDs
    class_dict = {
        'sargo picudo': 0,
        'salema': 1,
        'vieja': 2,
        'sargo breado': 3,
        'fula negra': 4,    
        'pejeverde': 5,
        'seifía': 6
    }

    # Crear la carpeta "coordenadas" si no existe
    output_dir = './data/coordenadas'
    os.makedirs(output_dir, exist_ok=True)

    # Parsear el archivo XML
    tree = ET.parse(xml_file)
    root = tree.getroot()

    # Recorrer cada objeto y extraer coordenadas
    for obj in root.findall('object'):
        name = obj.find('name').text
        class_id = class_dict.get(name, -1)

        bndbox = obj.find('bndbox')
        xmin = int(bndbox.find('xmin').text)
        ymin = int(bndbox.find('ymin').text)
        xmax = int(bndbox.find('xmax').text)
        ymax = int(bndbox.find('ymax').text)
        
        # Formato: class_id, x1, y1, width, height
        coords = f"{class_id}, {xmin}, {ymin}, {xmax - xmin}, {ymax - ymin}\n"
        
        # Escribir en el archivo correspondiente
        output_path = os.path.join(output_dir, f"{name}.txt")
        with open(output_path, 'a') as f:
            f.write(coords)
        
      # Ejecutar demo_label.py para cada .txt generado
        cmd = [
            "python", "./samurai-master/scripts/demo_label.py",
            "--video_path", video_path,
            "--txt_path", output_path,
            "--model_path", "./samurai-master/sam2/checkpoints/sam2.1_hiera_base_plus.pt",
            "--video_output_path", f"./result/demo{name}.mp4"
        ]
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()