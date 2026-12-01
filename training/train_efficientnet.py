"""
Colab / Kaggle Training Script for KisanMitra AI
Trains an EfficientNet-B0 or ViT model on PlantVillage / PlantDoc datasets using PyTorch + timm.

Usage:
    python training/train_efficientnet.py --data-dir data/plantvillage --arch efficientnet_b0 --epochs 12
"""

import argparse
from pathlib import Path
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
import timm

from backend.ml.disease_catalog import DISEASE_CATALOG


def parse_args():
    parser = argparse.ArgumentParser(description="Train KisanMitra AI crop disease classifier")
    parser.add_argument("--data-dir", type=Path, required=True, help="Root folder with train/ and val/ subfolders")
    parser.add_argument("--arch", type=str, default="efficientnet_b0", help="timm backbone (efficientnet_b0, vit_tiny_patch16_224)")
    parser.add_argument("--epochs", type=int, default=12)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--output", type=Path, default=Path("models/efficientnet_b0_kisanmitra.pth"))
    return parser.parse_args()


def main():
    args = parse_args()
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    train_tfm = transforms.Compose([
        transforms.RandomResizedCrop(224, scale=(0.75, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    val_tfm = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])

    train_ds = datasets.ImageFolder(args.data_dir / "train", transform=train_tfm)
    val_ds = datasets.ImageFolder(args.data_dir / "val", transform=val_tfm)
    train_loader = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True, num_workers=2)
    val_loader = DataLoader(val_ds, batch_size=args.batch_size, shuffle=False, num_workers=2)

    num_classes = len(train_ds.classes)
    model = timm.create_model(args.arch, pretrained=True, num_classes=num_classes).to(device)
    criterion = nn.CrossEntropyLoss(label_smoothing=0.05)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=args.epochs)

    best_acc = 0.0
    args.output.parent.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, args.epochs + 1):
        model.train()
        running_loss = 0.0
        for imgs, labels in train_loader:
            imgs, labels = imgs.to(device), labels.to(device)
            optimizer.zero_grad()
            logits = model(imgs)
            loss = criterion(logits, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * imgs.size(0)
        scheduler.step()

        model.eval()
        correct, total = 0, 0
        with torch.no_grad():
            for imgs, labels in val_loader:
                imgs, labels = imgs.to(device), labels.to(device)
                preds = model(imgs).argmax(dim=1)
                correct += (preds == labels).sum().item()
                total += labels.size(0)

        val_acc = correct / max(total, 1)
        print(f"Epoch {epoch:02d}/{args.epochs} | Loss: {running_loss / len(train_ds):.4f} | Val Acc: {val_acc:.4f}")

        if val_acc >= best_acc:
            best_acc = val_acc
            torch.save({
                "arch": args.arch,
                "class_ids": train_ds.classes if len(train_ds.classes) == len(DISEASE_CATALOG) else list(DISEASE_CATALOG.keys()),
                "state_dict": model.state_dict(),
                "val_acc": best_acc,
            }, args.output)
            print(f"Saved best checkpoint -> {args.output} (val_acc={best_acc:.4f})")


if __name__ == "__main__":
    main()
