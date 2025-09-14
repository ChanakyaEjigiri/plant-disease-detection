import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.preprocessing import image

MODEL_PATH = os.path.join('models', 'plant_disease_model.h5')
model = tf.keras.models.load_model(MODEL_PATH)
class_names = sorted(os.listdir('data/train'))  # Adjust path if needed

def predict_disease(img_path):
    img = image.load_img(img_path, target_size=(128, 128))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    predicted_class = class_names[np.argmax(predictions)]
    confidence = round(100 * np.max(predictions), 2)

    return {
        "disease": predicted_class,
        "confidence": f"{confidence}%",
        "recommendation": get_solution(predicted_class)
    }

def get_solution(disease):
    solutions = {
        "Tomato__Early_blight": "Apply copper-based fungicides weekly.",
        "Wheat__rust": "Use resistant varieties, avoid over-irrigation.",
    }
    return solutions.get(disease, "General care: remove infected leaves, avoid moisture.")
