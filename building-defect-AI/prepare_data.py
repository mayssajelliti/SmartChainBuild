import os
import tensorflow as tf
from sklearn.model_selection import train_test_split

RAW_DIR = "data"
BATCH_SIZE = 8

def create_tf_dataset():
    # Charger les chemins
    neg = [os.path.join(RAW_DIR, "Negative", f) for f in os.listdir(os.path.join(RAW_DIR, "Negative")) if f.endswith(".jpg")]
    pos = [os.path.join(RAW_DIR, "Positive", f) for f in os.listdir(os.path.join(RAW_DIR, "Positive")) if f.endswith(".jpg")]
    paths = neg + pos
    labels = [0] * len(neg) + [1] * len(pos)

    # Split stratifié
    train_p, tmp_p, train_l, tmp_l = train_test_split(paths, labels, test_size=0.3, random_state=42, stratify=labels)
    val_p, test_p, val_l, test_l = train_test_split(tmp_p, tmp_l, test_size=0.5, random_state=42, stratify=tmp_l)

    # Fonction de chargement
    def load(path, label):
        img = tf.io.read_file(path)
        img = tf.image.decode_jpeg(img, channels=3)
        img = tf.image.resize(img, [227, 227])
        return tf.cast(img, tf.float32) / 255.0, tf.cast(label, tf.int32)

    # Créer tf.data.Dataset
    train_ds = tf.data.Dataset.from_tensor_slices((train_p, train_l)).map(load, num_parallel_calls=tf.data.AUTOTUNE)
    val_ds = tf.data.Dataset.from_tensor_slices((val_p, val_l)).map(load, num_parallel_calls=tf.data.AUTOTUNE)
    test_ds = tf.data.Dataset.from_tensor_slices((test_p, test_l)).map(load, num_parallel_calls=tf.data.AUTOTUNE)

    # Optimiser
    train_ds = train_ds.cache().shuffle(1000).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
    val_ds = val_ds.cache().batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
    test_ds = test_ds.cache().batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

    return train_ds, val_ds, test_ds