import os
import tensorflow as tf
from dataset_loader import get_data_generators
from model_builder import build_model
from tensorflow.keras.models import load_model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
import pickle
import time

# ✅ Paths
train_dir = r"D:\projects\plantDiseaseDetetion\data\train"
test_dir = r"D:\projects\plantDiseaseDetetion\data\test"
model_save_path = r"models\plant_disease_model_V2.h5"

# ✅ Training config
image_size = (128, 128)
batch_size = 8
epochs = 10  # Increase this to continue training
input_shape = image_size + (3,)

# ✅ Auto-detect class count
num_classes = len(next(os.walk(train_dir))[1])
print(f"🔍 Detected {num_classes} classes.")

# ✅ Data generators
train_gen, test_gen = get_data_generators(
    train_dir, test_dir,
    image_size=image_size,
    batch_size=batch_size
)

# ✅ Load existing model or build new
if os.path.exists(model_save_path):
    print("🔁 Loading existing model...")
    model = load_model(model_save_path)
else:
    print("✨ No model found. Creating new...")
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

# ✅ Continue training
start = time.time()
history = model.fit(
    train_gen,
    validation_data=test_gen,
    epochs=epochs,  # Run 10 *more* epochs
    callbacks=callbacks,
    verbose=1
)
end = time.time()

# ✅ Save history
with open('training_history_v2_continued.pkl', 'wb') as f:
    pickle.dump(history.history, f)

print(f"\n✅ Continued training complete. Best model saved to: {model_save_path}")
print(f"⏱️ Time taken: {(end - start)/60:.2f} minutes")
