# train_cnn.py
import tensorflow as tf
from prepare_data import create_tf_dataset

# Charger les données
train_ds, val_ds, test_ds = create_tf_dataset()

# Créer le modèle
model = tf.keras.Sequential([
    tf.keras.layers.Conv2D(32, 3, activation='relu', input_shape=(227,227,3)),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Conv2D(64, 3, activation='relu'),
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

# Compiler
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Entraîner (3 époques)
model.fit(train_ds, validation_data=val_ds, epochs=3)

# Sauvegarder
model.save("models/best_model.h5")
print("✅ Modèle CNN entraîné et sauvegardé !")