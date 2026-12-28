# it wil contain all the reusable var and functions that can be imported in other file 

from pathlib import Path


DATA_DIR = Path(
    "/Users/bibekacharya/Documents/Documents/DL Projects/ChestXpert/"
    "src/chestxpert/data/data/raw/nih-chest-xray-14"
)


TARGET_LABELS = [
    "Atelectasis",
    "Cardiomegaly",
    "Consolidation",
    "Edema",
    "Effusion",
    "Pneumonia"
]



IMAGE_DIR = DATA_DIR / "images-224" / "images-224"
