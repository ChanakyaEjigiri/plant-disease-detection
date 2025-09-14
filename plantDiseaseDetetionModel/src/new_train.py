import os
import tensorflow as tf
from dataset_loader import get_data_generators
from model_builder import build_model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
import pickle
import time

# ✅ CPU performance tuning
tf.config.threading.set_intra_op_parallelism_threads(4)
tf.config.threading.set_inter_op_parallelism_threads(4)

# ✅ Paths
train_dir = r"D:\projects\plantDiseaseDetetion\data\train"
test_dir = r"D:\projects\plantDiseaseDetetion\data\test"
model_save_path = r"models\plant_disease_model_lessdata.h5"

# ✅ Lightweight settings for CPU
image_size = (128, 128)
batch_size = 8
epochs = 5  # You can increase later

# ✅ Detect number of classes dynamically
num_classes = len(next(os.walk(train_dir))[1])
input_shape = image_size + (3,)

print(f"🔍 Detected {num_classes} classes.")
print(f"🖼️ Image size: {image_size}, 🧺 Batch size: {batch_size}")

# ✅ Load dataset
train_gen, test_gen = get_data_generators(
    train_dir, test_dir,
    image_size=image_size,
    batch_size=batch_size
)

# ✅ Build model (MobileNetV2 or your custom CNN)
model = build_model(input_shape=input_shape, num_classes=num_classes)

# ✅ Callbacks
callbacks = [
    ModelCheckpoint(
        model_save_path,
        monitor='val_accuracy',
        save_best_only=True,
        verbose=1
    ),
    EarlyStopping(
        monitor='val_accuracy',
        patience=4,
        restore_best_weights=True,
        verbose=1
    )
]

# ✅ Train the model
start = time.time()
history = model.fit(
    train_gen,
    validation_data=test_gen,
    epochs=epochs,
    callbacks=callbacks,
    verbose=1
)
end = time.time()

# ✅ Save training history
with open('training_history_lessdata.pkl', 'wb') as f:
    pickle.dump(history.history, f)

print(f"\n✅ Training complete. Best model saved to: {model_save_path}")
print(f"⏱️ Total training time: {(end - start)/60:.2f} minutes")
