"""
scripts/prepare_combined_dataset.py
-----------------------------------
Builds a separate, enhanced dataset in `dataset/combined/` combining:
1. Original dataset from `dataset/raw_collected_images` (68 Leaf Blight + 6 Healthy)
2. Additional verified research-grade Gloriosa superba healthy images from `dataset/additional_verified_images`
3. Non-Gloriosa validation dataset from `dataset/non_gloriosa`

PRESERVES `dataset/organized` untouched!
Generates `dataset/combined/dataset_manifest.json` with full split accounting.
"""

import os
import shutil
import json
import random

SEED = 42
random.seed(SEED)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_GLORIOSA = os.path.join(BASE_DIR, "dataset", "raw_collected_images")
ADDITIONAL_GLORIOSA = os.path.join(BASE_DIR, "dataset", "additional_verified_images")
RAW_NON_GLORIOSA = os.path.join(BASE_DIR, "dataset", "non_gloriosa")
SUMMARY_JSON = os.path.join(BASE_DIR, "dataset", "image_analysis_summary.json")

COMBINED_DIR = os.path.join(BASE_DIR, "dataset", "combined")
MANIFEST_PATH = os.path.join(COMBINED_DIR, "dataset_manifest.json")

def create_splits(items, train_ratio=0.70, val_ratio=0.15):
    shuffled = list(items)
    random.shuffle(shuffled)
    n = len(shuffled)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    train_set = shuffled[:n_train]
    val_set = shuffled[n_train:n_train + n_val]
    test_set = shuffled[n_train + n_val:]
    return train_set, val_set, test_set

def main():
    print("[prepare_combined] Starting dataset preparation for dataset/combined...")
    os.makedirs(COMBINED_DIR, exist_ok=True)

    # 1. Load original metadata
    with open(SUMMARY_JSON, "r") as f:
        metadata = json.load(f)

    orig_healthy = [(RAW_GLORIOSA, m["filename"]) for m in metadata if m["assigned_severity"] == "Healthy"]
    orig_blight = [(RAW_GLORIOSA, m["filename"]) for m in metadata if m["assigned_severity"] != "Healthy"]

    # 2. Load additional verified healthy images
    add_files = [
        (ADDITIONAL_GLORIOSA, f)
        for f in os.listdir(ADDITIONAL_GLORIOSA)
        if f.lower().endswith((".jpg", ".jpeg", ".png")) and f.startswith("gloriosa_verified_")
    ]
    print(f"[prepare_combined] Original Healthy: {len(orig_healthy)}, Additional Verified Healthy: {len(add_files)}")
    print(f"[prepare_combined] Original Leaf Blight: {len(orig_blight)}")

    combined_healthy = orig_healthy + add_files
    print(f"[prepare_combined] Total Healthy in Combined Dataset: {len(combined_healthy)}")

    # 3. Stratified splits for Disease Detection
    h_train, h_val, h_test = create_splits(combined_healthy, train_ratio=0.70, val_ratio=0.15)
    b_train, b_val, b_test = create_splits(orig_blight, train_ratio=0.70, val_ratio=0.15)

    disease_dir = os.path.join(COMBINED_DIR, "disease_detection")
    if os.path.exists(disease_dir):
        shutil.rmtree(disease_dir)

    disease_splits = {
        "train": {"Healthy": h_train, "Leaf_Blight": b_train},
        "val": {"Healthy": h_val, "Leaf_Blight": b_val},
        "test": {"Healthy": h_test, "Leaf_Blight": b_test},
    }

    manifest_disease = {}
    for split_name, class_dict in disease_splits.items():
        manifest_disease[split_name] = {}
        for cls_name, items in class_dict.items():
            dest = os.path.join(disease_dir, split_name, cls_name)
            os.makedirs(dest, exist_ok=True)
            for src_dir, fname in items:
                shutil.copy2(os.path.join(src_dir, fname), os.path.join(dest, fname))
            manifest_disease[split_name][cls_name] = len(items)

    # 4. Stratified splits for Crop Validation
    # All Gloriosa vs Non-Gloriosa
    all_gloriosa = orig_healthy + orig_blight + add_files
    non_gloriosa_files = [
        (RAW_NON_GLORIOSA, f)
        for f in os.listdir(RAW_NON_GLORIOSA)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    g_train, g_val, g_test = create_splits(all_gloriosa, train_ratio=0.70, val_ratio=0.15)
    ng_train, ng_val, ng_test = create_splits(non_gloriosa_files, train_ratio=0.70, val_ratio=0.15)

    crop_dir = os.path.join(COMBINED_DIR, "crop_validation")
    if os.path.exists(crop_dir):
        shutil.rmtree(crop_dir)

    crop_splits = {
        "train": {"gloriosa_superba": g_train, "non_gloriosa": ng_train},
        "val": {"gloriosa_superba": g_val, "non_gloriosa": ng_val},
        "test": {"gloriosa_superba": g_test, "non_gloriosa": ng_test},
    }

    manifest_crop = {}
    for split_name, class_dict in crop_splits.items():
        manifest_crop[split_name] = {}
        for cls_name, items in class_dict.items():
            dest = os.path.join(crop_dir, split_name, cls_name)
            os.makedirs(dest, exist_ok=True)
            for src_dir, fname in items:
                shutil.copy2(os.path.join(src_dir, fname), os.path.join(dest, fname))
            manifest_crop[split_name][cls_name] = len(items)

    manifest = {
        "description": "Enhanced combined dataset with balanced Healthy Gloriosa superba samples",
        "dataset_name": "Gloriosa Superba Disease Detection - Combined v2",
        "crop_validation": manifest_crop,
        "disease_detection": manifest_disease,
        "split_ratios": {"train": 0.70, "val": 0.15, "test": 0.15},
        "random_seed": SEED,
    }

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print("[prepare_combined] Dataset preparation complete.")
    print(f"[prepare_combined] Manifest saved to {MANIFEST_PATH}")
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
