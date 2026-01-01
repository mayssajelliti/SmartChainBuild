# detector.py
import tensorflow as tf
from PIL import Image
import numpy as np
import os

MODEL_PATH = "models/best_model.h5"
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Modèle non trouvé : {MODEL_PATH}")

# ⚡ Charger le modèle sans compiler pour éviter l'erreur batch_shape
model = tf.keras.models.load_model(MODEL_PATH, compile=False)

# Recompiler après si besoin
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

def detect_crack(image_path: str):
    """
    Retourne un dict avec 'is_crack', 'confidence', 'model_version'
    """
    img = Image.open(image_path).convert("RGB").resize((227, 227))
    img_array = np.array(img).astype("float32") / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    confidence = float(model.predict(img_array, verbose=0)[0][0])
    is_crack = confidence > 0.5
    return {
        "is_crack": is_crack,
        "confidence": round(confidence, 3),
        "model_version": "cnn-custom-v1"
    }
