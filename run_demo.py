import os
import xml.etree.ElementTree as ET
import argparse
import subprocess

def main():
    parser = argparse.ArgumentParser(
        description="Extrae coordenadas de todos los XML y genera .txt + vídeos etiquetados"
    )
    parser.add_argument(
        "--data_dir",
        type=str,
        required=True,
        help="Carpeta que contiene pares .xml y .mp4 con el mismo nombre base"
    )
    args = parser.parse_args()
    data_dir = args.data_dir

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
    output_dir = os.path.join(data_dir, 'coordenadas')
    os.makedirs(output_dir, exist_ok=True)

    # Listar y ordenar archivos
    for fname in sorted(os.listdir(data_dir)):
        if not fname.lower().endswith('.xml'):
            continue

        xml_file   = os.path.join(data_dir, fname)
        stem       = os.path.splitext(fname)[0]
        video_path = os.path.join(data_dir, f"{stem}.mp4")

        if not os.path.exists(video_path):
            print(f"WARNING: no se encontró vídeo para {stem}, salto.")
            continue

        # Parsear el XML
        tree = ET.parse(xml_file)
        root = tree.getroot()

        occ_count = {}
        for obj in root.findall('object'):
            name  = obj.find('name').text
            cid   = class_dict.get(name, -1)
            box   = obj.find('bndbox')
            xmin  = int(box.find('xmin').text)
            ymin  = int(box.find('ymin').text)
            xmax  = int(box.find('xmax').text)
            ymax  = int(box.find('ymax').text)
            line  = f"{cid}, {xmin}, {ymin}, {xmax-xmin}, {ymax-ymin}\n"
    
            # Contador por clase para numerar archivos iguales
            occ_count[name] = occ_count.get(name, 0) + 1
            idx = occ_count[name]
            suffix = name if idx == 1 else f"{name}{idx}"
            txt_path = os.path.join(output_dir, f"{stem}_{suffix}.txt")
    
            # Escribir un .txt con una sola línea (un objeto)
            with open(txt_path, 'w') as f:
                f.write(line)
    
            # Etiquetar vídeo para este objeto concreto
            cmd = [
                "python", "./samurai-master/scripts/demo_label.py",
                "--video_path",        video_path,
                "--txt_path",          txt_path,
                "--model_path",        "./samurai-master/sam2/checkpoints/sam2.1_hiera_base_plus.pt",
                "--video_output_path", f"./result/demo_{stem}_{suffix}.mp4"
            ]
            subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()