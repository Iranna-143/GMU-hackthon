import io
import numpy as np
from PIL import Image, UnidentifiedImageError


def prepare_image(image_bytes, target_size, preprocessing_function):

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    try:
        image = Image.open(io.BytesIO(image_bytes))

        image = image.convert("RGB")

        image = image.resize(target_size)

        image_array = np.asarray(image, dtype=np.float32)

        image_array = preprocessing_function(image_array)

        image_array = np.expand_dims(image_array, axis=0)

        return image_array

    except (UnidentifiedImageError, OSError):
        raise ValueError("Invalid or corrupted image.")

    except Exception as error:
        raise ValueError(f"Image preprocessing failed: {error}")