import os
import cv2
import numpy as np
import tensorflow as tf

# Define the model path
MODEL_PATH = os.path.join("models", "plant_disease_model_V2.h5")

# Load the trained model
model = tf.keras.models.load_model(MODEL_PATH)

class_names = sorted([
    "Apple__Black_rot",
"Apple__Cedar_apple_rust",
"Apple__Healthy",
"Apple__Scab",
"Bell_pepper__Bacterial_spot",
"Bell_pepper__Healthy",
"Cherry__Healthy",
"Cherry__Powdery_mildew",
"Citrus__Black_spot",
"Citrus__Canker",
"Citrus__Greening",
"Citrus__Healthy",
"Corn__Common_rust",
"Corn__Gray_leaf_spot",
"Corn__Healthy",
"Corn__Northern_Leaf_Blight",
"Grape__Black_Measles",
"Grape__Black_rot",
"Grape__Healthy",
"Grape__Isariopsis_Leaf_Spot",
"Peach__Bacterial_spot",
"Peach__Healthy",
"Potato__Early_blight",
"Potato__Healthy",
"Potato__Late_blight",
"Potato__Leafroll_virus",
"Potato__Mosaic_virus",
"Potato__Spindle_tuber_viroid",
"Rice__Bacterial_Leaf_Blight",
"Rice__Brown_Spot",
"Rice__Healthy",
"Rice__Hispa",
"Rice__Leaf_Blast",
"Rice__Leaf_Scald",
"Rice__Narrow_Brown_Leaf_Spot",
"Rice__Neck_Blast",
"Rice__Sheath_Blight",
"Rice__Tungro",
"Strawberry__Angular_Leaf_Spot",
"Strawberry__Anthracnose",
"Strawberry__Blossom_Blight",
"Strawberry__Grey_Mold",
"Strawberry__Healthy",
"Strawberry__Leaf_Scorch",
"Strawberry__Leaf_Spot",
"Strawberry__Powdery_Mildew",
"Tomato__Bacterial_spot",
"Tomato__Early_blight",
"Tomato__Healthy",
"Tomato__Late_blight",
"Tomato__Leaf_Mold",
"Tomato__Mosaic_virus",
"Tomato__Septoria_leaf_spot",
"Tomato__Spider_mites",
"Tomato__Target_Spot",
"Tomato__Yellow_Leaf_Curl_Virus",
"Wheat__Black_Rust",
"Wheat__Brown_Rust",
"Wheat__Healthy",
"Wheat__Leaf_Blight",
"Wheat__Mildew",
"Wheat__Mite",
"Wheat__Septoria",
"Wheat__Smut",
"Wheat__Stem_Fly",
"Wheat__Yellow_Rust"
])

# Prediction function
def predict_disease(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (128, 128))  # Match training input size
    img = img / 255.0  # Normalize
    img = np.expand_dims(img, axis=0)  # Add batch dimension

    prediction = model.predict(img)
    pred_index = np.argmax(prediction)
    label = class_names[pred_index]
    print(label)
    return {"label": label}
