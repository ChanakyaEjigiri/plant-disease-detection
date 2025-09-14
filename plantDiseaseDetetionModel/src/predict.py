import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model

# Load model
model = load_model('models/plant_disease_model.h5')

# Define image path
img_path = r'C:\Users\chanakya\Downloads\download.jpeg'

# Define class names (same order as training folders)
class_names = sorted(os.listdir('../data/train'))  # adjust path if needed

# Load and preprocess image
img = cv2.imread(img_path)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# ✅ Resize to training size
img = cv2.resize(img, (128, 128))

# Normalize and expand dimensions
img_array = img / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
pred = model.predict(img_array)[0]
predicted_index = np.argmax(pred)
confidence = np.max(pred)

# Show result
predicted_class = class_names[predicted_index]
print(f"Prediction: {predicted_class} (confidence: {confidence:.2f})")

# Optional: Display image
plt.imshow(img)
plt.axis('off')
plt.title(f"{predicted_class} ({confidence:.2%})")
plt.show()
