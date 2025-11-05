import cv2
import os
import sys

def video_to_frames(video_path, output_folder):
    # 1) Crear carpeta de salida si no existe
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 2) Abrir el vídeo y comprobar
    cap = cv2.VideoCapture(video_path)
    print(f"Abriendo vídeo '{video_path}': isOpened = {cap.isOpened()}")
    if not cap.isOpened():
        print(f"Error abriendo el vídeo: {video_path}")
        return

    # 3) Preparar contador y nombre base
    frame_count = 0
    base = os.path.basename(output_folder.rstrip(os.sep))

    # 4) Leer todos los frames
    while True:
        ret, frame = cap.read()
        if not ret:
            print("No hay más frames (o error de lectura).")
            break

        # 5) Nombre de fichero: sólo basename + contador
        filename = f"{base}_{frame_count:05d}.jpg"
        frame_path = os.path.join(output_folder, filename)

        # 6) Guardar el frame
        if not cv2.imwrite(frame_path, frame):
            print(f"Falló al escribir: {frame_path}")

        frame_count += 1

    cap.release()
    print(f"Extraídos {frame_count} frames en '{output_folder}'.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python frames.py <ruta_del_video> <carpeta_de_salida>")
        sys.exit(1)

    video_path = sys.argv[1]
    output_folder = sys.argv[2]
    video_to_frames(video_path, output_folder)