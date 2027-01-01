from pathlib import Path

root = Path("/kaggle/input")
TARGET_LABELS = ["Atelectasis", "Cardiomegaly", "Consolidation", "Edema", "Effusion","Pneumonia"]
train_path = next(root.rglob("train_val.parquet"))
test_path = next(root.rglob("test.parquet"))
IMAGE_DIR = next(root.rglob("00000001_000.png")).parent