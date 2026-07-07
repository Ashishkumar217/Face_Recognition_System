import cv2
import os
import numpy as np
from PIL import Image

# Dataset folder
DATASET_DIR = "dataset"

# Create recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

label_ids = {}
current_id = 0

print("Reading images...")

# Read all images
for person_name in os.listdir(DATASET_DIR):

    person_path = os.path.join(DATASET_DIR, person_name)

    if not os.path.isdir(person_path):
        continue

    if person_name not in label_ids:
        label_ids[person_name] = current_id
        current_id += 1

    label = label_ids[person_name]

    for image_name in os.listdir(person_path):

        image_path = os.path.join(person_path, image_name)

        image = Image.open(image_path).convert("L")

        image_np = np.array(image, "uint8")

        faces.append(image_np)
        labels.append(label)

print("Training model...")

recognizer.train(faces, np.array(labels))

# Create trainer folder if not exists
os.makedirs("trainer", exist_ok=True)

# Save trained model
recognizer.save("trainer/trainer.yml")

# Save labels
with open("trainer/labels.txt", "w") as f:
    for name, idx in label_ids.items():
        f.write(f"{idx},{name}\n")

print("\nTraining Completed Successfully!")
print(f"People Trained : {len(label_ids)}")
print("Model saved in trainer/trainer.yml")