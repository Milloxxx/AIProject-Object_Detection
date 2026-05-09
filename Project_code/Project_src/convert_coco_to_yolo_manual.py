import json
from pathlib import Path

SOURCE_ROOT = Path("yolov7/customdata/images")
LABEL_ROOT = Path("yolov7/customdata/labels")

def convert_split(split):
    coco_path = SOURCE_ROOT / split / "_annotations.coco.json"
    image_dir = SOURCE_ROOT / split
    label_dir = LABEL_ROOT / split
    label_dir.mkdir(parents=True, exist_ok=True)

    print(f"Converting {split}: {coco_path}")

    with open(coco_path, "r", encoding="utf-8") as f:
        coco = json.load(f)

    categories = sorted(coco["categories"], key=lambda c: c["id"])
    cat_id_to_yolo_id = {cat["id"]: i for i, cat in enumerate(categories)}

    images = {img["id"]: img for img in coco["images"]}

    # Build lookup by filename because Cityscapes images are inside city subfolders
    image_lookup = {}
    for p in image_dir.rglob("*.png"):
        image_lookup[p.name] = p

    labels_by_image = {}

    for ann in coco["annotations"]:
        image_info = images.get(ann["image_id"])
        if image_info is None:
            continue

        filename = Path(image_info["file_name"]).name
        img_path = image_lookup.get(filename)

        if img_path is None:
            continue

        width = image_info["width"]
        height = image_info["height"]

        x, y, w, h = ann["bbox"]

        if w <= 0 or h <= 0:
            continue

        x_center = (x + w / 2) / width
        y_center = (y + h / 2) / height
        w_norm = w / width
        h_norm = h / height

        class_id = cat_id_to_yolo_id[ann["category_id"]]

        line = f"{class_id} {x_center:.6f} {y_center:.6f} {w_norm:.6f} {h_norm:.6f}"

        rel_img = img_path.relative_to(image_dir)
        label_path = label_dir / rel_img.with_suffix(".txt")

        labels_by_image.setdefault(label_path, []).append(line)

    # Create labels, including empty files for images with no objects
    for img_path in image_dir.rglob("*.png"):
        rel_img = img_path.relative_to(image_dir)
        label_path = label_dir / rel_img.with_suffix(".txt")
        label_path.parent.mkdir(parents=True, exist_ok=True)

        lines = labels_by_image.get(label_path, [])
        with open(label_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    print(f"Finished {split}. Created label files in {label_dir}")

convert_split("train")
convert_split("val")
print("Manual COCO-to-YOLO conversion complete.")