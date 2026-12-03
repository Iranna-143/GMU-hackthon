
from io import BytesIO
from typing import Literal

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field

from recommendation_engine import generate_recommendations
from weather_service import (
    get_weather_by_pincode,
    WeatherServiceError,
)


app = FastAPI(
    title="FasalDrishti AI Backend",
    description="Intelligent Farm Decision Support API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Response models
class Prediction(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)


class Weather(BaseModel):
    temperature: float
    humidity: float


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


# Home
@app.get("/")
def home():
    return {
        "message": "FasalDrishti AI Backend is running",
        "status": "success"
    }


# Health check
@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FasalDrishti AI"
    }


# Real weather endpoint
@app.get(
    "/api/weather/{pincode}",
    response_model=WeatherLocation
)
async def get_weather(pincode: str):

    try:
        weather = await get_weather_by_pincode(pincode)

        return weather

    except WeatherServiceError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Recommendation endpoint
@app.post(
    "/api/recommendations",
    response_model=RecommendationResponse
)
async def get_recommendations(
    crop: Literal["tomato", "chilli", "brinjal", "groundnut"] = Form(...),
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

    if not growth_stage.strip():
        raise HTTPException(
            status_code=422,
            detail="Growth stage cannot be empty."
        )

    weather = None
    location = None

    # If PIN code is supplied, retrieve real weather.
    if pincode and pincode.strip():

        try:
            weather_data = await get_weather_by_pincode(pincode)

            temperature = weather_data["temperature"]
            humidity = weather_data["humidity"]

            weather = {
                "temperature": temperature,
                "humidity": humidity,
            }

            location = (
                weather_data["place"]
                + ", "
                + weather_data["state"]
            )

        except WeatherServiceError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error)
            )

    elif temperature is not None or humidity is not None:

        # Manual weather values are useful for testing.
        if temperature is None or humidity is None:
            raise HTTPException(
                status_code=422,
                detail=(
                    "Provide both temperature and humidity "
                    "when testing without a PIN code."
                )
            )

        weather = {
            "temperature": temperature,
            "humidity": humidity,
        }

    # Generate farming recommendations
    result = generate_recommendations(
        crop=crop,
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
        **result,
        "weather": weather,
        "location": location,
    }


# Main crop analysis endpoint
@app.post("/api/analyze")
async def analyze_crop(
    image: UploadFile = File(...),
    crop: Literal["tomato", "chilli", "brinjal", "groundnut"] = Form(...),
    growth_stage: str = Form(...),
    pincode: str | None = Form(None),

    soil_ph: float | None = Form(None, ge=0, le=14),
    soil_n: float | None = Form(None, ge=0),
    soil_p: float | None = Form(None, ge=0),
    soil_k: float | None = Form(None, ge=0),

    language: Literal["en", "kn"] = Form("en")
):

    if not growth_stage.strip():
        raise HTTPException(
            status_code=422,
            detail="Growth stage cannot be empty."
        )

    if image.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Upload a JPG, PNG, or WEBP image."
        )

    image_data = await image.read()

    if not image_data:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )

    if len(image_data) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Image size must not exceed 5 MB."
        )

    try:
        with Image.open(BytesIO(image_data)) as uploaded_image:
            uploaded_image.verify()

    except (UnidentifiedImageError, OSError):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is not a valid image."
        )

    # Real disease prediction is still waiting for the AI model.
    raise HTTPException(
        status_code=503,
        detail=(
            "Image validation successful. "
            "AI disease prediction is not connected yet."
        )
    )
