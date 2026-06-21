import os
import io
import numpy as np
from PIL import Image
import tensorflow as tf

class FingerprintPredictor:
    def __init__(self, weights_path):
        self.weights_path = weights_path
        self.model = self._build_model()
        self.model.load_weights(self.weights_path)
        
        # Exact alphabetical mapping matching Keras flow_from_directory
        self.raw_classes = [
            'F_Left_index', 'F_Left_little', 'F_Left_middle', 'F_Left_ring', 'F_Left_thumb',
            'F_Right_index', 'F_Right_little', 'F_Right_middle', 'F_Right_ring', 'F_Right_thumb',
            'M_Left_index', 'M_Left_little', 'M_Left_middle', 'M_Left_ring', 'M_Left_thumb',
            'M_Right_index', 'M_Right_little', 'M_Right_middle', 'M_Right_ring', 'M_Right_thumb'
        ]

    def _build_model(self):
        """Recreates the Custom 4-Block CNN architecture from the notebook."""
        model = tf.keras.models.Sequential([
            tf.keras.Input(shape=(150, 150, 3)),
            tf.keras.layers.Conv2D(32, (3,3), activation='relu'),
            tf.keras.layers.MaxPooling2D(2, 2),
            tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
            tf.keras.layers.MaxPooling2D(2,2),
            tf.keras.layers.Conv2D(128, (3,3), activation='relu'),
            tf.keras.layers.MaxPooling2D(2,2),
            tf.keras.layers.Conv2D(128, (3,3), activation='relu'),
            tf.keras.layers.MaxPooling2D(2,2),
            tf.keras.layers.Flatten(),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(512, activation='relu'),
            tf.keras.layers.Dense(20, activation='softmax')  
        ])
        return model

    def _format_class_name(self, raw_name):
        """Formats 'M_Left_index' -> 'Male - Left Index Finger'"""
        parts = raw_name.split('_')
        gender = "Male" if parts[0] == "M" else "Female"
        hand = parts[1]
        finger = parts[2].capitalize()
        return f"{gender} - {hand} {finger} Finger"

    def predict(self, image_bytes):
        """
        Receives image bytes, preprocesses, and runs inference.
        Returns the formatted predicted class string and confidence.
        """
        # Load and preprocess exactly as the ImageDataGenerator did
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        img = img.resize((150, 150))
        img_array = np.array(img, dtype=np.float32)
        
        # ImageDataGenerator rescaled by 1./255
        img_array = img_array / 255.0
        
        # Expand dims to match batch shape (1, 150, 150, 3)
        img_array = np.expand_dims(img_array, axis=0)

        # Predict
        predictions = self.model.predict(img_array, verbose=0)
        class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][class_idx])
        
        raw_class = self.raw_classes[class_idx]
        formatted_class = self._format_class_name(raw_class)
        
        return {
            "prediction": formatted_class,
            "confidence": round(confidence * 100, 2),
            "raw_class": raw_class
        }
