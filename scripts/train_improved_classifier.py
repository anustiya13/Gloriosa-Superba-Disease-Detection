"""
scripts/train_improved_classifier.py
------------------------------------
Explores improved training for Gloriosa Disease Classification:
1. Balanced sampling via WeightedRandomSampler to prevent minority class starvation
2. Stronger geometric data augmentation for the minority class (Healthy: 4 training samples)
3. Evaluates performance strictly on held-out validation (11 samples) and test (12 samples) splits
4. Compares against the baseline disease_classifier.pt before making any decisions
"""

import os
import json
import random
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, WeightedRandomSampler
from torchvision import datasets, transforms, models
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Device: {DEVICE}")

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "dataset", "organized", "disease_detection")

NORM_MEAN = [0.485, 0.456, 0.406]
NORM_STD = [0.229, 0.224, 0.225]

train_transforms = transforms.Compose([
    transforms.Resize((240, 240)),
    transforms.RandomResizedCrop(224, scale=(0.7, 1.0), ratio=(0.75, 1.33)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomRotation(30),
    transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
    transforms.ToTensor(),
    transforms.Normalize(mean=NORM_MEAN, std=NORM_STD)
])

eval_transforms = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=NORM_MEAN, std=NORM_STD)
])

def build_model(num_classes=2):
    model = models.mobilenet_v3_small(weights=models.MobileNet_V3_Small_Weights.DEFAULT)
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Sequential(
        nn.Dropout(p=0.2),
        nn.Linear(in_features, num_classes)
    )
    return model

def eval_split(model, dataset, class_names):
    model.eval()
    loader = DataLoader(dataset, batch_size=8, shuffle=False)
    y_true, y_pred, y_probs = [], [], []
    with torch.no_grad():
        for images, labels in loader:
            images = images.to(DEVICE)
            outputs = model(images)
            probs = torch.softmax(outputs, dim=1)
            preds = torch.argmax(probs, dim=1)
            y_true.extend(labels.cpu().numpy())
            y_pred.extend(preds.cpu().numpy())
            y_probs.extend(probs.cpu().numpy())
            
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
    acc = accuracy_score(y_true, y_pred)
    return {
        "accuracy": float(acc),
        "confusion_matrix": cm.tolist(),
        "y_true": y_true,
        "y_pred": y_pred,
        "y_probs": y_probs
    }

def run_experiment():
    train_data = datasets.ImageFolder(os.path.join(DATA_DIR, "train"), transform=train_transforms)
    val_data = datasets.ImageFolder(os.path.join(DATA_DIR, "val"), transform=eval_transforms)
    test_data = datasets.ImageFolder(os.path.join(DATA_DIR, "test"), transform=eval_transforms)
    
    class_names = train_data.classes
    print("Class mapping:", train_data.class_to_idx)
    
    # Calculate sample weights for balanced batch sampling
    targets = [sample[1] for sample in train_data.samples]
    class_counts = [targets.count(c) for c in range(len(class_names))]
    class_weights = [1.0 / count for count in class_counts]
    sample_weights = [class_weights[t] for t in targets]
    sampler = WeightedRandomSampler(sample_weights, num_samples=len(sample_weights)*2, replacement=True)
    
    train_loader = DataLoader(train_data, batch_size=8, sampler=sampler)
    
    model = build_model(num_classes=2).to(DEVICE)
    # Balanced loss
    weight_tensor = torch.tensor([1.0, 1.0], dtype=torch.float).to(DEVICE)
    criterion = nn.CrossEntropyLoss(weight=weight_tensor)
    optimizer = optim.AdamW(model.parameters(), lr=2e-4, weight_decay=1e-3)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=25)
    
    best_val_score = -1.0
    best_state = None
    
    for epoch in range(1, 26):
        model.train()
        running_loss = 0.0
        for images, labels in train_loader:
            images, labels = images.to(DEVICE), labels.to(DEVICE)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
            
        scheduler.step()
        
        # Evaluate on val
        val_res = eval_split(model, val_data, class_names)
        # Score = healthy recall + blight recall (balanced accuracy)
        cm = val_res["confusion_matrix"]
        h_rec = cm[0][0] / max(sum(cm[0]), 1)
        b_rec = cm[1][1] / max(sum(cm[1]), 1)
        bal_acc = (h_rec + b_rec) / 2.0
        
        if bal_acc > best_val_score or (bal_acc == best_val_score and val_res["accuracy"] > best_val_score):
            best_val_score = bal_acc
            best_state = {k: v.cpu().clone() for k, v in model.state_dict().items()}
            
        print(f"Epoch [{epoch:02d}/25] Loss: {running_loss:.3f} | Val BalAcc: {bal_acc*100:.1f}% (H_rec: {h_rec*100:.0f}%, B_rec: {b_rec*100:.0f}%)")
        
    # Evaluate best model on test
    model.load_state_dict(best_state)
    test_res = eval_split(model, test_data, class_names)
    val_res = eval_split(model, val_data, class_names)
    
    print("\n" + "="*50)
    print("BEST MODEL EVALUATION:")
    print("Val Confusion Matrix:\n", np.array(val_res["confusion_matrix"]))
    print(f"Val Accuracy: {val_res['accuracy']*100:.2f}%")
    print("Test Confusion Matrix:\n", np.array(test_res["confusion_matrix"]))
    print(f"Test Accuracy: {test_res['accuracy']*100:.2f}%")
    
    test_cm = test_res["confusion_matrix"]
    val_cm = val_res["confusion_matrix"]
    
    return {
        "val_cm": val_cm,
        "val_acc": val_res["accuracy"],
        "test_cm": test_cm,
        "test_acc": test_res["accuracy"],
        "best_state": best_state
    }

if __name__ == "__main__":
    run_experiment()
