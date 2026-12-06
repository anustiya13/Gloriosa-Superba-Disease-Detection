"""
scripts/train_combined_model.py
-------------------------------
Trains Disease Classifier v2 on the enhanced combined dataset (dataset/combined).
Preserves original weights and dataset.
Saves:
- backend/app/ai/weights/disease_classifier_v2.pt
- reports/model_evaluation_report_v2.json
- reports/confusion_matrix_disease_classifier_v2.png
- reports/model_comparison_v1_vs_v2.json
"""

import os
import sys
import json
import random
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms, models
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"[train_v2] Using device: {DEVICE}")

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMBINED_DIR = os.path.join(BASE_DIR, "dataset", "combined", "disease_detection")
WEIGHTS_DIR = os.path.join(BASE_DIR, "backend", "app", "ai", "weights")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

ORIGINAL_REPORT = os.path.join(REPORTS_DIR, "model_evaluation_report.json")
V2_WEIGHTS = os.path.join(WEIGHTS_DIR, "disease_classifier_v2.pt")
V2_REPORT = os.path.join(REPORTS_DIR, "model_evaluation_report_v2.json")
V2_CM = os.path.join(REPORTS_DIR, "confusion_matrix_disease_classifier_v2.png")
COMPARISON_REPORT = os.path.join(REPORTS_DIR, "model_comparison_v1_vs_v2.json")

NORM_MEAN = [0.485, 0.456, 0.406]
NORM_STD = [0.229, 0.224, 0.225]

train_transforms = transforms.Compose([
    transforms.Resize((240, 240)),
    transforms.RandomResizedCrop(224, scale=(0.8, 1.0)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomRotation(15),
    transforms.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.15),
    transforms.ToTensor(),
    transforms.Normalize(mean=NORM_MEAN, std=NORM_STD)
])

eval_transforms = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=NORM_MEAN, std=NORM_STD)
])

def build_mobilenet_v3(num_classes):
    model = models.mobilenet_v3_small(weights=models.MobileNet_V3_Small_Weights.DEFAULT)
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Sequential(
        nn.Dropout(p=0.2),
        nn.Linear(in_features, num_classes)
    )
    return model

def main():
    print("[train_v2] Loading data from:", COMBINED_DIR)
    train_dir = os.path.join(COMBINED_DIR, "train")
    val_dir = os.path.join(COMBINED_DIR, "val")
    test_dir = os.path.join(COMBINED_DIR, "test")

    train_dataset = datasets.ImageFolder(train_dir, transform=train_transforms)
    val_dataset = datasets.ImageFolder(val_dir, transform=eval_transforms)
    test_dataset = datasets.ImageFolder(test_dir, transform=eval_transforms)

    class_names = train_dataset.classes
    print("[train_v2] Target classes:", class_names)
    print(f"[train_v2] Samples -> Train: {len(train_dataset)}, Val: {len(val_dataset)}, Test: {len(test_dataset)}")

    # Class weighting for balanced loss
    labels = [sample[1] for sample in train_dataset.samples]
    class_counts = [labels.count(c) for c in range(len(class_names))]
    total_samples = len(labels)
    class_weights = [total_samples / (len(class_names) * count) for count in class_counts]
    weight_tensor = torch.tensor(class_weights, dtype=torch.float32).to(DEVICE)
    print(f"[train_v2] Class counts: {dict(zip(class_names, class_counts))}")
    print(f"[train_v2] Computed class weights: {dict(zip(class_names, [round(w, 2) for w in class_weights]))}")

    train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=8, shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=8, shuffle=False)

    model = build_mobilenet_v3(len(class_names)).to(DEVICE)
    criterion = nn.CrossEntropyLoss(weight=weight_tensor)
    optimizer = optim.AdamW(model.parameters(), lr=0.0005, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=15)

    best_val_acc = 0.0
    best_weights = None
    epochs = 15

    history = {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []}

    print(f"\n[train_v2] Training MobileNetV3-Small for {epochs} epochs...")
    for epoch in range(epochs):
        model.train()
        t_loss, t_correct, t_total = 0.0, 0, 0
        for imgs, lbls in train_loader:
            imgs, lbls = imgs.to(DEVICE), lbls.to(DEVICE)
            optimizer.zero_grad()
            out = model(imgs)
            loss = criterion(out, lbls)
            loss.backward()
            optimizer.step()

            t_loss += loss.item() * imgs.size(0)
            _, preds = torch.max(out, 1)
            t_correct += (preds == lbls).sum().item()
            t_total += lbls.size(0)

        scheduler.step()
        train_loss = t_loss / t_total
        train_acc = t_correct / t_total

        model.eval()
        v_loss, v_correct, v_total = 0.0, 0, 0
        with torch.no_grad():
            for imgs, lbls in val_loader:
                imgs, lbls = imgs.to(DEVICE), lbls.to(DEVICE)
                out = model(imgs)
                loss = criterion(out, lbls)
                v_loss += loss.item() * imgs.size(0)
                _, preds = torch.max(out, 1)
                v_correct += (preds == lbls).sum().item()
                v_total += lbls.size(0)

        val_loss = v_loss / v_total
        val_acc = v_correct / v_total

        history["train_loss"].append(train_loss)
        history["train_acc"].append(train_acc)
        history["val_loss"].append(val_loss)
        history["val_acc"].append(val_acc)

        print(f"Epoch [{epoch+1:02d}/{epochs:02d}] Train Loss: {train_loss:.4f} Acc: {train_acc:.4f} | Val Loss: {val_loss:.4f} Acc: {val_acc:.4f}")

        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            best_weights = model.state_dict().copy()

    # Save best model separately
    torch.save({
        "model_state_dict": best_weights,
        "class_names": class_names,
        "val_acc": best_val_acc
    }, V2_WEIGHTS)
    print(f"\n[train_v2] Saved fine-tuned Disease Classifier v2 to: {V2_WEIGHTS}")

    # Evaluate on held-out test set
    model.load_state_dict(best_weights)
    model.eval()

    all_preds = []
    all_targets = []
    with torch.no_grad():
        for imgs, lbls in test_loader:
            imgs, lbls = imgs.to(DEVICE), lbls.to(DEVICE)
            out = model(imgs)
            _, preds = torch.max(out, 1)
            all_preds.extend(preds.cpu().numpy())
            all_targets.extend(lbls.cpu().numpy())

    test_acc = accuracy_score(all_targets, all_preds)
    report_dict = classification_report(all_targets, all_preds, target_names=class_names, output_dict=True)
    cm = confusion_matrix(all_targets, all_preds)

    print("\n--- TEST EVALUATION REPORT (DISEASE CLASSIFIER V2) ---")
    print(f"Test Accuracy: {test_acc * 100:.2f}%")
    print(classification_report(all_targets, all_preds, target_names=class_names))

    # Plot Confusion Matrix
    plt.figure(figsize=(6, 5))
    plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Greens)
    plt.title("Disease Classifier v2 - Confusion Matrix (Combined Dataset)")
    plt.colorbar()
    tick_marks = np.arange(len(class_names))
    plt.xticks(tick_marks, class_names, rotation=45)
    plt.yticks(tick_marks, class_names)
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            plt.text(j, i, format(cm[i, j], 'd'), horizontalalignment="center",
                     color="white" if cm[i, j] > cm.max() / 2.0 else "black")
    plt.ylabel('Ground Truth Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig(V2_CM, dpi=300)
    plt.close()

    v2_evaluation = {
        "test_accuracy": float(test_acc),
        "confusion_matrix": cm.tolist(),
        "classification_report": report_dict,
        "classes": class_names,
        "history": history,
        "model_architecture": "MobileNetV3-Small (Transfer Learning)",
        "input_resolution": "224x224",
        "dataset_name": "Gloriosa Superba Combined Dataset v2",
        "device": str(DEVICE)
    }

    with open(V2_REPORT, "w") as f:
        json.dump(v2_evaluation, f, indent=2)

    # Load original evaluation report for direct comparison
    comparison = {
        "model_v1_baseline": None,
        "model_v2_combined": {
            "test_accuracy": float(test_acc),
            "healthy_f1": report_dict.get("Healthy", {}).get("f1-score", 0.0),
            "blight_f1": report_dict.get("Leaf_Blight", {}).get("f1-score", 0.0),
            "macro_avg_f1": report_dict.get("macro avg", {}).get("f1-score", 0.0),
            "weighted_avg_f1": report_dict.get("weighted avg", {}).get("f1-score", 0.0),
            "support_healthy": report_dict.get("Healthy", {}).get("support", 0),
            "support_blight": report_dict.get("Leaf_Blight", {}).get("support", 0)
        }
    }

    if os.path.exists(ORIGINAL_REPORT):
        with open(ORIGINAL_REPORT, "r") as f:
            orig = json.load(f)
            v1_dc = orig.get("disease_classifier", {})
            v1_rep = v1_dc.get("classification_report", {})
            comparison["model_v1_baseline"] = {
                "test_accuracy": v1_dc.get("test_accuracy"),
                "healthy_f1": v1_rep.get("Healthy", {}).get("f1-score", 0.0),
                "blight_f1": v1_rep.get("Leaf_Blight", {}).get("f1-score", 0.0),
                "macro_avg_f1": v1_rep.get("macro avg", {}).get("f1-score", 0.0),
                "weighted_avg_f1": v1_rep.get("weighted avg", {}).get("f1-score", 0.0),
                "support_healthy": v1_rep.get("Healthy", {}).get("support", 0),
                "support_blight": v1_rep.get("Leaf_Blight", {}).get("support", 0)
            }

    with open(COMPARISON_REPORT, "w") as f:
        json.dump(comparison, f, indent=2)

    print(f"[train_v2] Comparison report saved to: {COMPARISON_REPORT}")
    print("\n--- BEFORE VS AFTER COMPARISON SUMMARY ---")
    print(json.dumps(comparison, indent=2))

if __name__ == "__main__":
    main()
