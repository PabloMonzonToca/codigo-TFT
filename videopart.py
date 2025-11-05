from moviepy import VideoFileClip
import os
import argparse
import subprocess

def cortar_video(video_path, video_id, cortes):
    # Asegura que la lista de cortes esté ordenada
    cortes = sorted(cortes)

    # Directorio de salida
    video_dir = os.path.dirname(video_path)

    # Cargar el video
    clip = VideoFileClip(video_path)
    fps = clip.fps
    total_frames = int(clip.duration * fps)

    # Convertir frames a tiempos en segundos
    cortes_segundos = [c / fps for c in cortes]

    # Construir los intervalos de corte
    tiempos = [0] + cortes_segundos + [clip.duration]

    for i in range(len(tiempos) - 1):
        inicio, fin = tiempos[i], tiempos[i+1]
        frame_final = cortes[i] if i < len(cortes) else total_frames - 1
        nombre_salida = os.path.join(video_dir, f"videos/{video_id:05d}_{frame_final:05d}.mp4")

        subclip = clip.subclipped(inicio, fin)

        # sólo habilita audio si el clip original lo tiene
        has_audio = clip.audio is not None
        subclip.write_videofile(
            nombre_salida,
            codec="libx264",
            audio=has_audio,
            audio_codec="aac" if has_audio else None
        )
        print(f"Guardado: {nombre_salida}")
        comando = (
            f"python samurai/labelimgprueba/frames.py "
            f".\\LasCanteras\\Test2023\\5\\videos\\{video_id:05d}_{frame_final:05d}.mp4 "
            f".\\LasCanteras\\Test2023\\5\\videos\\{video_id:05d}_{frame_final:05d} "
        )
        subprocess.run(comando, shell=True)

    clip.close()

# Ejemplo de uso
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Corta un vídeo en segmentos dados puntos de fotograma."
    )
    parser.add_argument("video_path", help="Ruta al archivo de vídeo")
    parser.add_argument("video_id", type=int, help="ID numérico para nombrar los clips")
    parser.add_argument(
        "cortes",
        nargs="+",
        type=int,
        help="Lista de puntos de corte en número de fotograma (separados por espacio)"
    )
    args = parser.parse_args()
    cortar_video(args.video_path, args.video_id, args.cortes)
