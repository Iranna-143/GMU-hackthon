
import os
import json
import io

import numpy as np
import tensorflow as tf

from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image, UnidentifiedImageError
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input


app = Flask(__name__)
CORS(app)

# ------------------------------------------------
# CONFIGURATION
# ------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "tomato_model.keras"
)

CLASS_NAMES_PATH = os.path.join(
    BASE_DIR, "models", "class_names.json"
)

IMG_SIZE = (224, 224)

CONFIDENCE_THRESHOLD = 0.60

SUPPORTED_CROPS = [
    "tomato",
    "chilli",
    "brinjal",
    "groundnut"
]

# ------------------------------------------------
# LOAD MODEL ONCE
# ------------------------------------------------

model = None
class_names = []


def load_ai_model():

    global model, class_names

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Trained tomato model not found."
        )

    if not os.path.exists(CLASS_NAMES_PATH):
        raise FileNotFoundError(
            "Class names file not found."
        )

    model = tf.keras.models.load_model(MODEL_PATH)

    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    if len(class_names) != model.output_shape[-1]:
        raise ValueError(
            "Number of class names does not match model outputs."
        )

    print("Tomato AI model loaded successfully!")
    print("Number of disease classes:", len(class_names))


# ------------------------------------------------
# IMAGE PREPROCESSING
# ------------------------------------------------

def prepare_image(image_bytes):

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    try:

        image = Image.open(
            io.BytesIO(image_bytes)
        )

        image = image.convert("RGB")

        image = image.resize(IMG_SIZE)

        image_array = np.asarray(
            image,
            dtype=np.float32
        )

        # Same preprocessing used during training
        image_array = preprocess_input(image_array)

        image_array = np.expand_dims(
            image_array,
            axis=0
        )

        return image_array

    except (UnidentifiedImageError, OSError):
        raise ValueError("Invalid or corrupted image.")


# ------------------------------------------------
# FORMAT DISEASE NAME
# ------------------------------------------------

def format_disease_name(class_name):

    name = class_name.replace("Tomato___", "")

    name = name.replace("_", " ")

    return name.title()


# ------------------------------------------------
# HOME ROUTE
# ------------------------------------------------

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "success": True,
        "message": "FasalDrishti AI Service is running",
        "model_loaded": model is not None,
        "available_ai_crop": "tomato"
    })


# ------------------------------------------------
# PREDICTION ROUTE
# ------------------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:

        return jsonify({
            "success": False,
            "error": "Please upload a leaf image"
        }), 400

    crop = request.form.get(
        "crop", ""
    ).strip().lower()

    language = request.form.get(
        "language", "en"
    ).strip().lower()

    if crop not in SUPPORTED_CROPS:

        return jsonify({
            "success": False,
            "error": "Unsupported crop"
        }), 400

    if language not in ["en", "kn"]:

        return jsonify({
            "success": False,
            "error": "Unsupported language. Use en or kn."
        }), 400

    # Only tomato has a trained classification model
    if crop != "tomato":

        return jsonify({
            "success": False,
            "crop": crop,
            "prediction_available": False,
            "message": (
                "Disease classification model is not "
                "available for this crop yet."
            )
        }), 501

    if model is None:

        return jsonify({
            "success": False,
            "error": "AI model is not loaded."
        }), 503

    try:

        image_file = request.files["image"]

        image_bytes = image_file.read()

        processed_image = prepare_image(image_bytes)

        # Run AI prediction
        predictions = model.predict(
            processed_image,
            verbose=0
        )

        predicted_index = int(
            np.argmax(predictions[0])
        )

        confidence = float(
            predictions[0][predicted_index]
        )

        disease_class = class_names[predicted_index]

        disease_name = format_disease_name(
            disease_class
        )

        # Handle low-confidence predictions
        if confidence < CONFIDENCE_THRESHOLD:

            return jsonify({
                "success": True,
                "crop": crop,
                "prediction_available": True,
                "reliable_prediction": False,
                "message": (
                    "Low confidence. Please upload "
                    "a clearer leaf image."
                ),
                "confidence": round(confidence, 4)
            })

        return jsonify({

            "success": True,

            "crop": crop,

            "prediction_available": True,

            "reliable_prediction": True,

            "disease": disease_name,

            "disease_class": disease_class,

            "confidence": round(confidence, 4),

            "confidence_percentage": round(
                confidence * 100, 2
            ),

            "language": language

        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception as error:

        print("Prediction error:", error)

        return jsonify({
            "success": False,
            "error": "Prediction failed."
        }), 500


# ------------------------------------------------
# START FLASK SERVER
# ------------------------------------------------

if __name__ == "__main__":

    try:
        load_ai_model()

    except Exception as error:
        print("MODEL LOADING ERROR:", error)

    app.run(
        host="0.0.0.0",
        port=8000,
        debug=False
    )
