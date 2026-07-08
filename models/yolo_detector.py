"""
YOLO-based Rare Aurora Form Detector
======================================

Object detection model for identifying fine-scale auroral structures
(FAEs, spirals, etc.) in all-sky images (ASI).

Based on YOLOv9 architecture, initialized with small-FOV pretrained weights,
then progressively adapted to ASI via feedback-guided learning.

Reference:
  Zhai C Q, Wang Q. Retrieving rare aurora forms from all-sky images
  via synthetic-to-real progressive learning. Adv Polar Sci, 2026.

Uses: Ultralytics YOLO (https://github.com/ultralytics/ultralytics)
"""

import os
import torch
import numpy as np
from pathlib import Path
from typing import List, Tuple, Optional, Dict


class AuroraDetector:
    """
    YOLO-based rare aurora form detector with progressive learning support.

    Pipeline:
      1. Pretrain on small-FOV images (2,886 FAE images)
      2. Use CycleGAN to synthesize ASI with rare morphology
      3. Progressive fine-tuning with pseudo-label feedback
    """

    def __init__(
        self,
        model_path: str = "yolov9-c.pt",
        device: str = "cuda",
        conf_threshold: float = 0.5,
        iou_threshold: float = 0.45,
    ):
        """
        Args:
            model_path: Path to YOLO model weights
            device: 'cuda' or 'cpu'
            conf_threshold: Confidence threshold for detection
            iou_threshold: NMS IoU threshold
        """
        self.device = device
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold

        # In practice, use ultralytics YOLO
        # from ultralytics import YOLO
        # self.model = YOLO(model_path)
        self.model_path = model_path
        self.model = None  # Will be loaded from ultralytics

    def load_model(self):
        """Load YOLO model (ultralytics)."""
        try:
            from ultralytics import YOLO
            self.model = YOLO(self.model_path)
            self.model.to(self.device)
            print(f"[AuroraDetector] Loaded {self.model_path}")
        except ImportError:
            print("[AuroraDetector] Install: pip install ultralytics")

    def pretrain_small_fov(
        self,
        data_yaml: str,
        epochs: int = 100,
        imgsz: int = 640,
        batch: int = 16,
    ):
        """
        Pretrain on labeled small-FOV aurora images.

        Dataset: 2,308 train / 578 test FAE images
        Image size: 1024x1024 -> resized to 640x640
        """
        results = self.model.train(
            data=data_yaml,
            epochs=epochs,
            imgsz=imgsz,
            batch=batch,
            device=self.device,
            name="aurora_small_fov_pretrain",
            exist_ok=True,
            # Data augmentation
            hsv_h=0.015, hsv_s=0.7, hsv_v=0.4,
            degrees=10.0, translate=0.1, scale=0.5,
            flipud=0.5, fliplr=0.5,
            mosaic=1.0, mixup=0.1,
        )
        return results

    def progressive_finetune(
        self,
        data_yaml: str,
        num_rounds: int = 5,
        epochs_per_round: int = 30,
        conf_threshold: float = 0.5,
    ) -> List[Dict]:
        """
        Feedback-guided progressive learning across multiple rounds.

        For each round:
          1. Inference on real ASI -> pseudo-labels (high-confidence only)
          2. ~5% difficult cases manually verified
          3. Merge pseudo-labels + real labels into new training set
          4. Fine-tune detector
          5. Evaluate mAP50, mAP50:95

        Paper result: mAP50 improved from 17.4% -> 58.7% over 5 rounds

        Returns:
            List of per-round metrics [{'round': i, 'mAP50': x, 'mAP50_95': y}, ...]
        """
        all_metrics = []

        for round_idx in range(1, num_rounds + 1):
            print(f"\n{'='*50}")
            print(f"Progressive Round {round_idx}/{num_rounds}")
            print(f"{'='*50}")

            # Step 1: Generate pseudo-labels on real ASI
            pseudo_labels = self._generate_pseudo_labels(
                data_yaml, conf_threshold
            )

            # Step 2: ~5% low-confidence cases for manual review
            # (simulated; in practice, human annotator reviews uncertain detections)
            hard_cases = self._select_hard_cases(pseudo_labels, ratio=0.05)

            # Step 3: Update training set
            self._update_training_data(pseudo_labels, hard_cases)

            # Step 4: Fine-tune
            results = self._finetune_round(
                data_yaml, epochs=epochs_per_round, round_idx=round_idx
            )

            # Step 5: Evaluate
            metrics = self._evaluate_round(results)
            metrics['round'] = round_idx
            all_metrics.append(metrics)

            print(f"Round {round_idx}: mAP50={metrics['mAP50']:.1%}, "
                  f"mAP50:95={metrics['mAP50_95']:.1%}")

        return all_metrics

    def detect(self, image_path: str) -> List[Dict]:
        """
        Detect rare aurora forms in a single ASI.

        Returns:
            List of detections: [{bbox, confidence, class_name}, ...]
        """
        if self.model is None:
            self.load_model()

        results = self.model.predict(
            image_path,
            conf=self.conf_threshold,
            iou=self.iou_threshold,
            device=self.device,
        )

        detections = []
        for r in results:
            boxes = r.boxes
            if boxes is not None:
                for box in boxes:
                    detections.append({
                        'bbox': box.xyxy[0].tolist(),
                        'confidence': float(box.conf[0]),
                        'class_name': self.model.names[int(box.cls[0])],
                    })
        return detections

    def _generate_pseudo_labels(self, data_yaml, conf_threshold):
        """Run inference on unlabeled ASI and collect high-confidence predictions."""
        # In practice: model.predict() on all ASI images
        pass

    def _select_hard_cases(self, pseudo_labels, ratio=0.05):
        """Select lowest-confidence detections for manual review."""
        pass

    def _update_training_data(self, pseudo_labels, hard_cases):
        """Merge verified pseudo-labels into training dataset."""
        pass

    def _finetune_round(self, data_yaml, epochs, round_idx):
        """Fine-tune detector for one adaptation round."""
        return self.model.train(
            data=data_yaml,
            epochs=epochs,
            imgsz=640,
            batch=16,
            device=self.device,
            name=f"aurora_progressive_round{round_idx}",
            exist_ok=True,
            # Cosine annealing LR schedule (from paper)
            cos_lr=True,
            lr0=0.001, lrf=0.01,
            warmup_epochs=3,
        )

    def _evaluate_round(self, results) -> Dict:
        """Extract mAP metrics from training results."""
        return {
            'mAP50': results.results_dict.get('metrics/mAP50(B)', 0.0),
            'mAP50_95': results.results_dict.get('metrics/mAP50-95(B)', 0.0),
        }


# ============================================================
# Dataset Configuration (from paper)
# ============================================================
# Small-FOV (FAEs):
#   - Total: 2,886 images (2,308 train / 578 test)
#   - Source: Antarctic Zhongshan Station, G-band (OI 557.7 nm)
#   - Resolution: 1024x1024 -> train at 640x640
#
# ASI (All-Sky Images):
#   - Total: 424 labeled images (324 train / 100 test)
#   - + synthetic ASI from CycleGAN (1,000 images)
#   - 23 years continuous observation (1995-2018)
#
# Progressive Learning Schedule:
#   Round 1: synthetic ASI only -> mAP50 ~17.4%
#   Round 2: + high-conf pseudo-labels
#   Round 3: + refined pseudo-labels
#   Round 4: + hard case corrections
#   Round 5: full dataset -> mAP50 58.7%
#
# Hardware: NVIDIA RTX 3080 Ti, PyTorch 1.9.1
