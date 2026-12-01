"""
Export trained PyTorch EfficientNet checkpoint -> ONNX -> Quantized TFLite for Offline Mobile (Flutter / React Native).

Usage:
    python training/export_tflite.py --checkpoint models/efficientnet_b0_kisanmitra.pth --out-dir models/exported
"""

import argparse
from pathlib import Path
import subprocess
import torch
import timm


def parse_args():
    parser = argparse.ArgumentParser(description="Export PyTorch checkpoint to ONNX and TFLite")
    parser.add_argument("--checkpoint", type=Path, default=Path("models/efficientnet_b0_kisanmitra.pth"))
    parser.add_argument("--out-dir", type=Path, default=Path("models/exported"))
    return parser.parse_args()


def main():
    args = parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    ckpt = torch.load(args.checkpoint, map_location="cpu")
    arch = ckpt.get("arch", "efficientnet_b0")
    class_ids = ckpt["class_ids"]

    model = timm.create_model(arch, pretrained=False, num_classes=len(class_ids))
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    onnx_path = args.out_dir / f"{arch}_kisanmitra.onnx"
    dummy = torch.randn(1, 3, 224, 224)
    torch.onnx.export(
        model,
        dummy,
        str(onnx_path),
        input_names=["leaf_image"],
        output_names=["disease_logits"],
        opset_version=17,
    )
    print(f"Exported ONNX model: {onnx_path}")

    # Convert ONNX -> TensorFlow SavedModel -> TFLite INT8 using onnx2tf
    tf_dir = args.out_dir / "tf_saved_model"
    subprocess.run(
        ["onnx2tf", "-i", str(onnx_path), "-o", str(tf_dir), "-oiqt"],
        check=True,
    )
    print(f"Exported INT8 quantized TFLite model inside: {tf_dir}")


if __name__ == "__main__":
    main()
