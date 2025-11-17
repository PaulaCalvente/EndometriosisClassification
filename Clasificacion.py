import json
import os
import shutil

BASE = "Diagnosticos/Glenda_v1.5_classes"
COCO_PATH = os.path.join(BASE, "coco.json")
FRAMES = os.path.join(BASE, "frames")
ANNOTS = os.path.join(BASE, "annots")

OUTPUT = "dataset_clasificado"

# Colores que definen las clases
COLOR_TO_CLASS = {
    "#be3ecc": "peritoneum",
    "#5d59fe": "ovary",
    "#91d28a": "die",
    "#eeec32": "uterus",
}

NO_PATH_EXT = {".jpg"}  

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def safe_copy(src, dst):
    """Copia un archivo evitando sobrescribir por nombres duplicados."""
    base, ext = os.path.splitext(dst)
    counter = 1
    while os.path.exists(dst):
        dst = f"{base}_{counter}{ext}"
        counter += 1
    shutil.copy(src, dst)

def process_pathologies():
    """Clasifica imágenes patológicas según el color en coco.json."""
    ensure_dir(OUTPUT)

    # Crear carpetas de clase
    for cls in COLOR_TO_CLASS.values():
        ensure_dir(os.path.join(OUTPUT, cls))

    # Cargar COCO
    with open(COCO_PATH, "r") as f:
        coco = json.load(f)

    # Mapa id imagen → filename
    image_map = {img["id"]: img["file_name"] for img in coco["images"]}

    # Recorrer anotaciones
    for ann in coco["annotations"]:
        color = ann.get("color", "").lower()
        img_id = ann["image_id"]

        if color not in COLOR_TO_CLASS:
            print(f"[AVISO] Color desconocido: {color}")
            continue

        class_name = COLOR_TO_CLASS[color]

        # Archivo de imagen .jpg
        filename_jpg = image_map[img_id]
        img_path = os.path.join(FRAMES, filename_jpg)

        # Archivo de anotación .png
        filename_png = filename_jpg.replace(".jpg", ".png")
        ann_path = os.path.join(ANNOTS, filename_png)

        if not os.path.exists(img_path):
            print(f"[ERROR] Imagen no encontrada: {img_path}")
            continue

        if not os.path.exists(ann_path):
            print(f"[ERROR] Anotación PNG no encontrada: {ann_path}")
            continue

        # Destinos
        dst_img = os.path.join(OUTPUT, class_name, filename_jpg)
        dst_ann = os.path.join(OUTPUT, class_name, filename_png)

        shutil.copy(img_path, dst_img)
        shutil.copy(ann_path, dst_ann)

        print(f"{filename_jpg} → {class_name}")

def process_no_pathology():
    """Copia todas las imágenes .jpg de no_pathology a dataset_clasificado/no_pathology."""
    NO_PATH = "Diagnosticos/no_pathology/frames"
    DEST = os.path.join(OUTPUT, "no_pathology")

    ensure_dir(DEST)

    for root, dirs, files in os.walk(NO_PATH):
        for file in files:
            ext = os.path.splitext(file)[1].lower()

            if ext not in NO_PATH_EXT:
                continue

            src = os.path.join(root, file)
            dst = os.path.join(DEST, file)

            safe_copy(src, dst)
            print(f"No-pathology copiada: {file}")


if __name__ == "__main__":
    process_pathologies()
    process_no_pathology()

    print("\n Procesamiento completado con éxito.")


