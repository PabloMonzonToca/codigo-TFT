import argparse
import os
import os.path as osp
import random
import numpy as np
import cv2
import torch
import gc
import sys
sys.path.append("./sam2")
from sam2.build_sam import build_sam2_video_predictor

# Genera tantos colores como objetos (o más)
def generate_colors(n):
    return [(
        random.randint(0, 255),
        random.randint(0, 255),
        random.randint(0, 255),
    ) for _ in range(n)]

def load_txt(gt_path):
    """
    Lee todas las líneas del txt y devuelve:
      prompts: List[ Tuple[ bbox=(x,y,w,h), class_name=str ] ]
    """
    prompts = []
    with open(gt_path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = [p.strip() for p in line.strip().split(",")]
            if len(parts) != 5:
                continue
            cls, xs, ys, ws, hs = parts
            x, y, w, h = map(int, (xs, ys, ws, hs))
            prompts.append(((x, y, w, h), cls))
    return prompts

def determine_model_cfg(model_path):
    if "large" in model_path:
        return "configs/samurai/sam2.1_hiera_l.yaml"
    elif "base_plus" in model_path:
        return "configs/samurai/sam2.1_hiera_b+.yaml"
    elif "small" in model_path:
        return "configs/samurai/sam2.1_hiera_s.yaml"
    elif "tiny" in model_path:
        return "configs/samurai/sam2.1_hiera_t.yaml"
    else:
        raise ValueError("Unknown model size in path!")

def prepare_frames_or_path(video_path):
    if video_path.endswith(".mp4") or osp.isdir(video_path):
        return video_path
    else:
        raise ValueError("Invalid video_path: must be .mp4 or a directory.")

def zfill_in_name(nombre: int, ndig: int) -> str:
    return f"{nombre:0{ndig}d}"

def to_yolo_without_class(box, img_w: int, img_h: int):
    """
    box = (x, y, w, h)
    devuelve: "x_center_norm y_center_norm w_norm h_norm"
    """
    x, y, w, h = box
    x_c = x + w / 2.0
    y_c = y + h / 2.0
    return f"{x_c/img_w:.6f} {y_c/img_h:.6f} {w/img_w:.6f} {h/img_h:.6f}"

def main(args):
    # 1) Inicializamos predictor
    model_cfg = determine_model_cfg(args.model_path)
    predictor = build_sam2_video_predictor(model_cfg, args.model_path, device="cuda:0")
    frames_or_path = prepare_frames_or_path(args.video_path)

    # 2) Cargamos todos los prompts (varias clases)
    prompts = load_txt(args.txt_path)
    colors = generate_colors(len(prompts))

    # 3) Pre-carga de frames (si queremos vídeo + máscara)
    if args.save_to_video:
        if osp.isdir(args.video_path):
            frames = sorted([
                osp.join(args.video_path, f)
                for f in os.listdir(args.video_path)
                if f.lower().endswith((".jpg", ".jpeg"))
            ])
            loaded_frames = [cv2.imread(p) for p in frames]
        else:
            cap = cv2.VideoCapture(args.video_path)
            loaded_frames = []
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                loaded_frames.append(frame)
            cap.release()
        if not loaded_frames:
            raise RuntimeError("No se cargaron frames.")
        height, width = loaded_frames[0].shape[:2]
        frame_rate = cap.get(cv2.CAP_PROP_FPS) if not osp.isdir(args.video_path) else args.frame_rate
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(args.video_output_path, fourcc, frame_rate, (width, height))

    # 4) Loop de SAM
    with torch.inference_mode(), torch.autocast("cuda", dtype=torch.float16):
        state = predictor.init_state(frames_or_path, offload_video_to_cpu=True)

        # Registramos TODOS los objetos en frame 0
        for obj_id, (bbox, _) in enumerate(prompts):
            predictor.add_new_points_or_box(
                state,
                box=(bbox[0], bbox[1], bbox[0] + bbox[2], bbox[1] + bbox[3]),
                frame_idx=0,
                obj_id=obj_id
            )

        # Procesamos cada frame
        os.makedirs("coordenadas", exist_ok=True)
        for frame_idx, object_ids, masks in predictor.propagate_in_video(state):
            # Calculamos bbox a partir de cada máscara
            bbox_to_vis = {}
            for obj_id, mask in zip(object_ids, masks):
                mask = mask[0].cpu().numpy() > 0.0
                ys, xs = np.where(mask)
                if len(xs) == 0:
                    bbox = (0, 0, 0, 0)
                else:
                    x_min, x_max = xs.min(), xs.max()
                    y_min, y_max = ys.min(), ys.max()
                    bbox = (x_min, y_min, x_max - x_min, y_max - y_min)
                bbox_to_vis[obj_id] = bbox

            # Escritura de .txt YOLO (nombre de clase + coords normalizadas)
            txt_path = osp.join("coordenadas", f"{zfill_in_name(frame_idx, 12)}.txt")
            with open(txt_path, 'w', encoding='utf-8') as f:
                for obj_id, bbox in bbox_to_vis.items():
                    cls_name = prompts[obj_id][1]
                    yolo_str = to_yolo_without_class(bbox, width, height)
                    f.write(f"{cls_name} {yolo_str}\n")

            # Dibujado y vídeo opcional
            if args.save_to_video:
                img = loaded_frames[frame_idx].copy()
                # máscaras semitransparentes
                for obj_id, mask in zip(object_ids, masks):
                    m = mask[0].cpu().numpy() > 0.0
                    color = colors[obj_id]
                    overlay = np.zeros_like(img, dtype=np.uint8)
                    overlay[m] = color
                    img = cv2.addWeighted(img, 1.0, overlay, 0.3, 0)
                # bounding boxes
                for obj_id, bbox in bbox_to_vis.items():
                    x, y, w, h = bbox
                    cv2.rectangle(img, (x, y), (x + w, y + h), colors[obj_id], 2)
                out.write(img)

        if args.save_to_video:
            out.release()

    # Liberar memoria
    del predictor, state
    gc.collect()
    torch.clear_autocast_cache()
    torch.cuda.empty_cache()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--video_path",       required=True, help="Vídeo o carpeta de frames")
    parser.add_argument("--txt_path",         required=True, help="Archivo .txt con clases y cajas")
    parser.add_argument("--model_path",       required=True, help="Checkpoint SAM2")
    parser.add_argument("--video_output_path", default="demo.mp4", help="Salida de vídeo")
    parser.add_argument("--save_to_video", default=True, help="Save results to a video.")
    parser.add_argument("--frame_rate",       type=float, default=30.0,  help="FPS si la entrada es carpeta")
    args = parser.parse_args()
    main(args)
