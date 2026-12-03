import os
import tensorflow as tf

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "models",
    "tomato_model.keras"
)

model = None


def load_model():

    global model

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Trained tomato model not found: {MODEL_PATH}"
        )

    try:
        model = tf.keras.models.load_model(MODEL_PATH)

        print("Tomato disease model loaded successfully.")

        return model

    except Exception as error:
        raise RuntimeError(
            f"Model loading failed: {error}"
        )


def get_model():
    return model