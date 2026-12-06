# ============================================================
# ai/model_service.py
#
# ══════════════════════════════════════════════════════════════
# AI MODEL INTEGRATION LAYER
#
# Real PyTorch MobileNetV3 model integration with fallback support.
# ══════════════════════════════════════════════════════════════

import os
import random
import json
from pathlib import Path
from PIL import Image
import torch
import torch.nn as nn
from torchvision import transforms, models
import cv2
import numpy as np

from app.config import settings

# ── Model State ─────────────────────────────────────────────
# Models are loaded once when the application starts
_gloriosa_validator = None   # Crop validation model (Gloriosa vs Non-Gloriosa)
_disease_classifier = None   # Disease classification model (Healthy vs Leaf Blight)
_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ImageNet normalization parameters
NORM_MEAN = [0.485, 0.456, 0.406]
NORM_STD = [0.229, 0.224, 0.225]

_inference_transforms = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=NORM_MEAN, std=NORM_STD)
])

def _build_mobilenet_v3(num_classes: int):
    model = models.mobilenet_v3_small(weights=None)
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Sequential(
        nn.Dropout(p=0.2),
        nn.Linear(in_features, num_classes)
    )
    return model

_validator_classes = ["gloriosa_superba", "non_gloriosa"]
_disease_classes = ["Healthy", "Leaf_Blight"]

def load_models():
    """
    Load AI models on application startup.
    Loads explicit weights for crop validation and disease classification.
    """
    global _gloriosa_validator, _disease_classifier, _validator_classes, _disease_classes

    if settings.MOCK_AI:
        print("[model_service] MOCK_AI=true — running in mock mode.")
        return

    weights_dir = Path(__file__).parent / "weights"
    validator_path = weights_dir / "crop_validator.pt"
    classifier_path = weights_dir / "disease_classifier.pt"

    print(f"[model_service] Loading models onto device: {_device}...")

    # 1. Load Crop Validator
    if validator_path.exists():
        try:
            checkpoint = torch.load(validator_path, map_location=_device, weights_only=False)
            model = _build_mobilenet_v3(num_classes=2)
            model.load_state_dict(checkpoint["model_state_dict"])
            model.to(_device)
            model.eval()
            _gloriosa_validator = model
            if "classes" in checkpoint:
                _validator_classes = list(checkpoint["classes"])
            print(f"[model_service] Successfully loaded Crop Validator ({validator_path.name}) with classes: {_validator_classes}")
        except Exception as e:
            print(f"[model_service] Error: Failed to load crop validator: {e}")
            raise RuntimeError(f"Failed to load crop validator weights: {e}") from e
    else:
        print(f"[model_service] Crop validator weights not found at {validator_path}")
        if not settings.MOCK_AI:
            raise FileNotFoundError(f"Crop validator weights not found at {validator_path}")

    # 2. Load Disease Classifier (explicitly use validated disease_classifier.pt)
    if classifier_path.exists():
        try:
            checkpoint = torch.load(classifier_path, map_location=_device, weights_only=False)
            model = _build_mobilenet_v3(num_classes=2)
            state_dict = checkpoint["model_state_dict"] if (isinstance(checkpoint, dict) and "model_state_dict" in checkpoint) else checkpoint
            model.load_state_dict(state_dict)
            model.to(_device)
            model.eval()
            _disease_classifier = model
            if isinstance(checkpoint, dict) and "classes" in checkpoint:
                _disease_classes = list(checkpoint["classes"])
            print(f"[model_service] Successfully loaded Disease Classifier ({classifier_path.name}) with classes: {_disease_classes}")
        except Exception as e:
            print(f"[model_service] Error: Failed to load disease classifier: {e}")
            raise RuntimeError(f"Failed to load disease classifier weights: {e}") from e
    else:
        print(f"[model_service] Disease classifier weights not found at {classifier_path}")
        if not settings.MOCK_AI:
            raise FileNotFoundError(f"Disease classifier weights not found at {classifier_path}")

    print("[model_service] AI models initialized successfully.")


# ── Core Inference Functions ──────────────────────────────────

def validate_gloriosa(image_path: str) -> dict:
    """
    Determine whether the image contains a Gloriosa superba plant.
    Returns:
        {
            "is_gloriosa": bool,
            "confidence": float   # 0.0 – 1.0
        }
    """
    global _gloriosa_validator
    if _gloriosa_validator is None and not settings.MOCK_AI:
        load_models()

    if settings.MOCK_AI or _gloriosa_validator is None:
        is_valid = random.random() < 0.85
        confidence = round(random.uniform(0.80, 0.99) if is_valid else random.uniform(0.05, 0.40), 2)
        return {"is_gloriosa": is_valid, "confidence": confidence}

    try:
        with Image.open(image_path) as img:
            img_rgb = img.convert("RGB")
            tensor = _inference_transforms(img_rgb).unsqueeze(0).to(_device)

        with torch.no_grad():
            outputs = _gloriosa_validator(tensor)
            probs = torch.softmax(outputs, dim=1)[0]
            # Class 0: gloriosa_superba, Class 1: non_gloriosa
            gloriosa_prob = float(probs[0].item())
            non_gloriosa_prob = float(probs[1].item())

        is_gloriosa = gloriosa_prob >= 0.50
        confidence = round(gloriosa_prob if is_gloriosa else non_gloriosa_prob, 3)
        return {
            "is_gloriosa": is_gloriosa,
            "confidence": confidence
        }
    except Exception as e:
        print(f"[model_service] Error during crop validation inference on {image_path}: {e}")
        raise RuntimeError(f"Crop validation inference failed: {e}") from e


def predict_disease(image_path: str) -> dict:
    """
    Classify the disease visible in the image using the trained MobileNetV3 disease classifier.
    Classes: Index 0: Healthy, Index 1: Leaf Blight
    Returns:
        {
            "disease_detected": bool,
            "disease_name": str | None,
            "confidence": float
        }
    """
    global _disease_classifier
    if _disease_classifier is None and not settings.MOCK_AI:
        load_models()

    if settings.MOCK_AI or _disease_classifier is None:
        diseases = [
            {"disease_detected": False, "disease_name": None,         "confidence": round(random.uniform(0.92, 0.99), 2)},
            {"disease_detected": True,  "disease_name": "Leaf Blight", "confidence": round(random.uniform(0.85, 0.98), 2)},
        ]
        return random.choice(diseases)

    try:
        with Image.open(image_path) as img:
            img_rgb = img.convert("RGB")
            tensor = _inference_transforms(img_rgb).unsqueeze(0).to(_device)

        with torch.no_grad():
            outputs = _disease_classifier(tensor)
            probs = torch.softmax(outputs, dim=1)[0]
            healthy_prob = float(probs[0].item())
            blight_prob = float(probs[1].item())
            pred_idx = int(torch.argmax(probs).item())

        # Exact class mapping: Index 0 = Healthy, Index 1 = Leaf_Blight
        if pred_idx == 0:
            return {
                "disease_detected": False,
                "disease_name": None,
                "confidence": round(healthy_prob, 3)
            }
        else:
            return {
                "disease_detected": True,
                "disease_name": "Leaf Blight",
                "confidence": round(blight_prob, 3)
            }
    except Exception as e:
        print(f"[model_service] Error during disease prediction inference on {image_path}: {e}")
        raise RuntimeError(f"Disease prediction inference failed: {e}") from e


def predict_severity(image_path: str, disease_name: str | None) -> str:
    """
    Assess the severity level of the detected disease using foliage and lesion segmentation.
    Formula: S = (Ad / A) * 100%
      A  = Total green foliage area in pixels
      Ad = Diseased/chlorotic/necrotic lesion area in pixels

    Returns:
        "Healthy" | "Mild" | "Moderate" | "Severe"
    """
    if not disease_name or disease_name == "Healthy":
        return "Healthy"

    if settings.MOCK_AI:
        return random.choice(["Mild", "Moderate", "Severe"])

    try:
        img = cv2.imread(image_path)
        if img is None:
            return "Mild"

        h, w = img.shape[:2]
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        # 1. Segment foliage mask: H in [25, 95], S >= 30, V >= 30
        plant_mask = cv2.inRange(hsv, (25, 30, 30), (95, 255, 255))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        plant_mask = cv2.morphologyEx(plant_mask, cv2.MORPH_CLOSE, kernel)
        plant_mask = cv2.morphologyEx(plant_mask, cv2.MORPH_OPEN, kernel)

        plant_area = int(np.count_nonzero(plant_mask))
        if plant_area == 0:
            plant_area = max(int(h * w * 0.4), 1)
            plant_mask = np.ones((h, w), dtype=np.uint8) * 255

        # 2. Chlorosis / yellow discoloration: H in [18, 37], S >= 45, V >= 50
        yellow_mask = cv2.inRange(hsv, (18, 45, 50), (37, 255, 255))
        yellow_in_leaf = cv2.bitwise_and(yellow_mask, yellow_mask, mask=plant_mask)

        # 3. Necrotic / blight lesions: H in [8, 20], S in [40, 210], V in [25, 175]
        brown_mask = cv2.inRange(hsv, (8, 40, 25), (20, 210, 175))
        brown_in_leaf = cv2.bitwise_and(brown_mask, brown_mask, mask=plant_mask)

        lesion_mask = cv2.bitwise_or(yellow_in_leaf, brown_in_leaf)
        lesion_area = int(np.count_nonzero(lesion_mask))

        severity_pct = (lesion_area / plant_area) * 100.0

        # For confirmed disease detection, lesion severity is graded as Mild, Moderate, or Severe:
        if severity_pct < 18.0:
            return "Mild"
        elif severity_pct < 38.0:
            return "Moderate"
        else:
            return "Severe"
    except Exception as e:
        print(f"[model_service] Error during severity calculation on {image_path}: {e}")
        return "Mild"


# ── Recommendation Generator ─────────────────────────────────

DISEASE_RECOMMENDATIONS = {
    None: [
        "Continue regular watering and monitoring.",
        "Maintain good soil nutrition and drainage.",
        "Inspect plants weekly for early signs of disease.",
    ],
    "Leaf Blight": [
        "Remove severely affected leaves immediately and dispose away from the field.",
        "Avoid overhead irrigation to minimize leaf moisture duration.",
        "Apply copper oxychloride (0.25%) or mancozeb (0.2%) as recommended for Gloriosa superba.",
        "Ensure proper vine trellising and spacing to promote airflow.",
        "Repeat preventive spraying after 7–10 days if humid conditions persist.",
    ],
    "Stem Rot": [
        "Remove the affected plant to prevent spread to neighboring vines.",
        "Do not replant in the same soil immediately.",
        "Improve drainage and aeration in the planting ridges.",
        "Apply systemic fungicide (carbendazim 0.1%) to surrounding soil drench.",
        "Use certified disease-free tubers for replanting.",
    ],
    "Mosaic Virus": [
        "Rogue and safely destroy affected vines showing severe mosaic mottling.",
        "Control aphid vectors using neem seed kernel extract (NSKE 5%) or recommended bio-pesticide.",
        "Wash hands and shears with soap before handling healthy plants.",
        "Use virus-indexed tubers for planting stock.",
        "There is no direct chemical cure for viral infection; focus on vector suppression.",
    ],
    "Root Rot": [
        "Reduce watering frequency immediately; prevent waterlogging around roots.",
        "Improve soil drainage and ridge height around the root zone.",
        "Drench root zone with Trichoderma viride or copper hydroxide solution.",
        "Carefully inspect tubers for soft rot before storage or next season planting.",
        "Avoid excessive nitrogen fertilization.",
    ],
}

SEVERITY_EXTRA_RECOMMENDATIONS = {
    "Severe": [
        "Consult a local agricultural extension officer or KVK specialist immediately.",
        "Isolate heavily infected field plots and suspend overhead sprinkler irrigation.",
    ],
    "Moderate": [
        "Begin recommended fungicide/IPM intervention within 24 to 48 hours.",
        "Inspect the field 5 days post-application to evaluate response.",
    ],
    "Mild": [
        "Monitor closely for the next 7 days and prune initial localized leaf spots.",
        "Early prophylactic botanical or bio-fungicide treatment is recommended.",
    ],
}


def get_recommendations(disease_name: str | None, severity: str) -> list[str]:
    """
    Build recommendation list based on disease and severity.
    """
    base = DISEASE_RECOMMENDATIONS.get(disease_name, DISEASE_RECOMMENDATIONS[None])
    extra = SEVERITY_EXTRA_RECOMMENDATIONS.get(severity, [])
    return base + extra
