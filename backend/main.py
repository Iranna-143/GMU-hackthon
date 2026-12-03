
import asyncio
import logging
import math
import os
import re
import warnings

from io import BytesIO
from typing import Literal

from fastapi import (
    FastAPI,
    File,
    Form,
    HTTPException,
    UploadFile,
)
from fastapi.middleware.cors import CORSMiddleware
from PIL import (
    Image,
    ImageOps,
    UnidentifiedImageError,
)
from pydantic import BaseModel, Field

from recommendation_engine import generate_recommendations
from weather_service import (
    get_weather_by_pincode,
    WeatherServiceError,
)


# --------------------------------------------------
# LOGGING
# --------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fasaldrishti")


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

MAX_IMAGE_SIZE = int(
    os.getenv("MAX_UPLOAD_BYTES", str(5 * 1024 * 1024))
)

ALLOWED_MIME_TYPES = {
    "image/jpeg": "JPEG",
    "image/png": "PNG",
    "image/webp": "WEBP",
}

FRONTEND_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]


# --------------------------------------------------
# AI SERVICE INTEGRATION
# --------------------------------------------------
# Expected future file:
# backend/disease_service.py
#
# Expected function:
# predict_disease(image_bytes, language="en")
#
# The application can start even when the trained
# model or AI service is not available yet.

try:
    from disease_service import predict_disease

    AI_SERVICE_AVAILABLE = True
    logger.info("AI disease service imported successfully.")

except ImportError as error:
    predict_disease = None
    AI_SERVICE_AVAILABLE = False

    logger.warning(
        "AI disease service is not available yet: %s",
        error,
    )


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="FasalDrishti AI Backend",
    description="Intelligent Farm Decision Support API",
    version="1.1.0",
)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


# --------------------------------------------------
# CROP NORMALIZATION
# --------------------------------------------------

# The frontend may display "Peanuts", while the
# recommendation engine uses "groundnut".

CROP_ALIASES = {
    "tomato": "tomato",
    "chilli": "chilli",
    "brinjal": "brinjal",
    "groundnut": "groundnut",
    "peanuts": "groundnut",
    "peanut": "groundnut",
}


def normalize_crop(crop: str) -> str:
    normalized = crop.strip().lower()

    if normalized not in CROP_ALIASES:
        raise HTTPException(
            status_code=422,
            detail=(
                "Unsupported crop. Supported crops are "
                "Tomato, Chilli, Brinjal and Peanuts."
            ),
        )

    return CROP_ALIASES[normalized]


# --------------------------------------------------
# LANGUAGE SUPPORT
# --------------------------------------------------

def localized_message(language: str, english: str, kannada: str) -> str:
    if language == "kn":
        return kannada

    return english


# --------------------------------------------------
# RESPONSE MODELS
# --------------------------------------------------

class Prediction(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)


class Weather(BaseModel):
    # Null is allowed when weather information is
    # unavailable. No values will be invented.
    temperature: float | None = None
    humidity: float | None = None


class WeatherLocation(BaseModel):
    temperature: float
    humidity: float
    place: str
    state: str
    pincode: str


class Recommendation(BaseModel):
    priority: Literal["high", "medium", "low"]
    title: str
    reason: str


class AnalyzeResponse(BaseModel):
    prediction: Prediction
    weather: Weather
    recommendations: list[Recommendation]
    needs_expert_review: bool


class RecommendationResponse(BaseModel):
    recommendations: list[Recommendation]
    needs_expert_review: bool
    weather: Weather | None = None
    location: str | None = None


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "FasalDrishti AI Backend is running",
        "status": "success",
    }


# Support both health-check URLs.
@app.get("/health")
@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FasalDrishti AI",
        "ai_service_available": AI_SERVICE_AVAILABLE,
    }


# --------------------------------------------------
# PINCODE VALIDATION
# --------------------------------------------------

def validate_pincode(pincode: str):
    if not re.fullmatch(r"[0-9]{6}", pincode.strip()):
        raise HTTPException(
            status_code=422,
            detail="Enter a valid six-digit Indian PIN code.",
        )


# --------------------------------------------------
# WEATHER SERVICE HELPER
# --------------------------------------------------

async def fetch_weather_safely(pincode: str | None):
    if not pincode or not pincode.strip():
        return (
            {
                "temperature": None,
                "humidity": None,
            },
            None,
        )

    validate_pincode(pincode)

    try:
        weather_data = await get_weather_by_pincode(
            pincode.strip()
        )

        weather = {
            "temperature": float(weather_data["temperature"]),
            "humidity": float(weather_data["humidity"]),
        }

        location = (
            f'{weather_data["place"]}, '
            f'{weather_data["state"]}'
        )

        return weather, location

    except WeatherServiceError as error:
        logger.warning(
            "Weather information unavailable: %s",
            error,
        )

        # Continue without weather rather than
        # inventing temperature or humidity.
        return (
            {
                "temperature": None,
                "humidity": None,
            },
            None,
        )


# --------------------------------------------------
# IMAGE VALIDATION
# --------------------------------------------------

async def read_and_validate_image(image: UploadFile):
    if image.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=415,
            detail=(
                "Upload a valid JPG, PNG or WEBP image."
            ),
        )

    image_data = bytearray()

    # Read in chunks to limit memory consumption.
    while True:
        chunk = await image.read(1024 * 1024)

        if not chunk:
            break

        image_data.extend(chunk)

        if len(image_data) > MAX_IMAGE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Image size must not exceed 5 MB.",
            )

    if not image_data:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty.",
        )

    try:
        with warnings.catch_warnings():
            warnings.simplefilter(
                "error",
                Image.DecompressionBombWarning,
            )

            with Image.open(BytesIO(image_data)) as uploaded_image:
                actual_format = uploaded_image.format

                expected_format = ALLOWED_MIME_TYPES.get(
                    image.content_type
                )

                if actual_format != expected_format:
                    raise HTTPException(
                        status_code=400,
                        detail="Image content does not match its file type.",
                    )

                if uploaded_image.width * uploaded_image.height > 40_000_000:
                    raise HTTPException(
                        status_code=413,
                        detail="Image dimensions are too large.",
                    )

                uploaded_image.verify()

    except HTTPException:
        raise

    except (
        UnidentifiedImageError,
        OSError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
    ):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is not a valid image.",
        )

    return bytes(image_data)


# --------------------------------------------------
# WEATHER ENDPOINT
# --------------------------------------------------

@app.get(
    "/api/weather/{pincode}",
    response_model=WeatherLocation,
)
async def get_weather(pincode: str):

    validate_pincode(pincode)

    try:
        weather = await get_weather_by_pincode(pincode)

        return weather

    except WeatherServiceError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# --------------------------------------------------
# RECOMMENDATION ENDPOINT
# --------------------------------------------------

@app.post(
    "/api/recommendations",
    response_model=RecommendationResponse,
)
async def get_recommendations(
    crop: str = Form(...),
    growth_stage: str = Form(...),
    language: Literal["en", "kn"] = Form("en"),

    pincode: str | None = Form(None),

    soil_ph: float | None = Form(None, ge=0, le=14),
    soil_n: float | None = Form(None, ge=0),
    soil_p: float | None = Form(None, ge=0),
    soil_k: float | None = Form(None, ge=0),

    temperature: float | None = Form(None, ge=-10, le=60),
    humidity: float | None = Form(None, ge=0, le=100),
):

    crop_name = normalize_crop(crop)

    if not growth_stage.strip():
        raise HTTPException(
            status_code=422,
            detail="Growth stage cannot be empty.",
        )

    weather = None
    location = None

    if pincode and pincode.strip():
        weather, location = await fetch_weather_safely(pincode)

        temperature = weather["temperature"]
        humidity = weather["humidity"]

    elif temperature is not None or humidity is not None:

        if temperature is None or humidity is None:
            raise HTTPException(
                status_code=422,
                detail=(
                    "Provide both temperature and humidity "
                    "when testing without a PIN code."
                ),
            )

        weather = {
            "temperature": temperature,
            "humidity": humidity,
        }

    result = generate_recommendations(
        crop=crop_name,
        growth_stage=growth_stage,
        language=language,
        soil_ph=soil_ph,
        soil_n=soil_n,
        soil_p=soil_p,
        soil_k=soil_k,
        temperature=temperature,
        humidity=humidity,
    )

    return {
        "recommendations": result.get("recommendations", []),
        "needs_expert_review": result.get(
            "needs_expert_review",
            False,
        ),
        "weather": weather,
        "location": location,
    }


# --------------------------------------------------
# MAIN CROP ANALYSIS ENDPOINT
# --------------------------------------------------

@app.post(
    "/api/analyze",
    response_model=AnalyzeResponse,
)
async def analyze_crop(
    image: UploadFile = File(...),

    crop: str = Form(...),
    growth_stage: str = Form(...),

    pincode: str | None = Form(None),

    soil_ph: float | None = Form(None, ge=0, le=14),
    soil_n: float | None = Form(None, ge=0),
    soil_p: float | None = Form(None, ge=0),
    soil_k: float | None = Form(None, ge=0),

    language: Literal["en", "kn"] = Form("en"),
):

    # 1. Validate crop.
    crop_name = normalize_crop(crop)

    # 2. Validate growth stage.
    if not growth_stage.strip():
        raise HTTPException(
            status_code=422,
            detail=localized_message(
                language,
                "Growth stage cannot be empty.",
                "ಬೆಳವಣಿಗೆಯ ಹಂತವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
            ),
        )

    # 3. Validate and read uploaded image.
    image_data = await read_and_validate_image(image)

    # 4. Check whether actual AI model is available.
    if not AI_SERVICE_AVAILABLE or predict_disease is None:
        raise HTTPException(
            status_code=503,
            detail=localized_message(
                language,
                (
                    "Image validation successful, but AI disease "
                    "prediction is not available yet. "
                    "The trained model has not been connected."
                ),
                (
                    "ಚಿತ್ರದ ಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾಗಿದೆ. "
                    "ಆದರೆ ತರಬೇತಿ ಪಡೆದ AI ಮಾದರಿ ಇನ್ನೂ ಸಂಪರ್ಕಗೊಂಡಿಲ್ಲ."
                ),
            ),
        )

    # 5. Run the real AI prediction.
    try:
        prediction_result = await asyncio.to_thread(
            predict_disease,
            image_data,
            language=language,
        )

    except Exception:
        logger.exception("AI prediction failed.")

        raise HTTPException(
            status_code=503,
            detail=localized_message(
                language,
                "AI prediction is temporarily unavailable.",
                "AI ರೋಗ ಪತ್ತೆ ಸೇವೆ ತಾತ್ಕಾಲಿಕವಾಗಿ ಲಭ್ಯವಿಲ್ಲ.",
            ),
        )

    if not isinstance(prediction_result, dict):
        raise HTTPException(
            status_code=500,
            detail="AI service returned an invalid result.",
        )

    label = prediction_result.get("label")
    confidence = prediction_result.get("confidence")

    if not label or confidence is None:
        raise HTTPException(
            status_code=500,
            detail="AI service returned incomplete prediction data.",
        )

    try:
        confidence = float(confidence)

    except (ValueError, TypeError):
        raise HTTPException(
            status_code=500,
            detail="AI confidence value is invalid.",
        )

    if not math.isfinite(confidence) or not 0 <= confidence <= 1:
        raise HTTPException(
            status_code=500,
            detail="AI confidence must be between 0 and 1.",
        )

    # Default to expert review if the AI module
    # does not explicitly return a review decision.
    ai_needs_review = prediction_result.get(
        "needs_expert_review",
        True,
    )

    # 6. Obtain weather safely.
    weather, location = await fetch_weather_safely(pincode)

    temperature = weather["temperature"]
    humidity = weather["humidity"]

    # 7. Generate recommendations using the actual inputs.
    try:
        recommendation_result = generate_recommendations(
            crop=crop_name,
            growth_stage=growth_stage,
            language=language,
            soil_ph=soil_ph,
            soil_n=soil_n,
            soil_p=soil_p,
            soil_k=soil_k,
            temperature=temperature,
            humidity=humidity,
        )

    except Exception:
        logger.exception("Recommendation generation failed.")

        raise HTTPException(
            status_code=500,
            detail=localized_message(
                language,
                "Unable to generate recommendations.",
                "ಕೃಷಿ ಸಲಹೆಗಳನ್ನು ರಚಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",
            ),
        )

    recommendations = recommendation_result.get(
        "recommendations",
        [],
    )

    recommendation_needs_review = recommendation_result.get(
        "needs_expert_review",
        False,
    )

    # 8. Return the agreed response structure.
    return {
        "prediction": {
            "label": label,
            "confidence": confidence,
        },
        "weather": weather,
        "recommendations": recommendations,
        "needs_expert_review": (
            bool(ai_needs_review)
            or bool(recommendation_needs_review)
        ),
    }
