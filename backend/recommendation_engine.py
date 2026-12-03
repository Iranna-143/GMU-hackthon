
from typing import Literal


Language = Literal["en", "kn"]

CROP_GUIDANCE = {
    "tomato": {
        "en": "Inspect tomato leaves, stems, flowers and fruits for spots, wilting or pest damage.",
        "kn": "ಟೊಮೇಟೊ ಎಲೆಗಳು, ಕಾಂಡಗಳು, ಹೂವುಗಳು ಮತ್ತು ಹಣ್ಣುಗಳನ್ನು ಕಲೆಗಳು, ಬಾಡುವಿಕೆ ಅಥವಾ ಕೀಟ ಹಾನಿಗಾಗಿ ಪರಿಶೀಲಿಸಿ.",
    },
    "chilli": {
        "en": "Inspect chilli leaves, buds, flowers and fruits for curling, spots or pest damage.",
        "kn": "ಮೆಣಸಿನಕಾಯಿ ಎಲೆಗಳು, ಮೊಗ್ಗುಗಳು, ಹೂವುಗಳು ಮತ್ತು ಹಣ್ಣುಗಳನ್ನು ಸುರುಳಿಯಾಗುವಿಕೆ, ಕಲೆಗಳು ಅಥವಾ ಕೀಟ ಹಾನಿಗಾಗಿ ಪರಿಶೀಲಿಸಿ.",
    },
    "brinjal": {
        "en": "Inspect brinjal leaves, stems and fruits for holes, wilting or pest damage.",
        "kn": "ಬದನೆಕಾಯಿ ಎಲೆಗಳು, ಕಾಂಡಗಳು ಮತ್ತು ಹಣ್ಣುಗಳನ್ನು ರಂಧ್ರಗಳು, ಬಾಡುವಿಕೆ ಅಥವಾ ಕೀಟ ಹಾನಿಗಾಗಿ ಪರಿಶೀಲಿಸಿ.",
    },
    "groundnut": {
        "en": "Inspect groundnut leaves and plants regularly. Avoid unnecessary disturbance around plants during pegging and pod development.",
        "kn": "ಕಡಲೆಕಾಯಿ ಎಲೆಗಳು ಮತ್ತು ಗಿಡಗಳನ್ನು ನಿಯಮಿತವಾಗಿ ಪರಿಶೀಲಿಸಿ. ಕಾಯಿ ಕಟ್ಟುವ ಮತ್ತು ಕಾಯಿ ಬೆಳೆಯುವ ಹಂತದಲ್ಲಿ ಗಿಡಗಳ ಸುತ್ತಲಿನ ಮಣ್ಣನ್ನು ಅನಗತ್ಯವಾಗಿ ಅಲುಗಾಡಿಸಬೇಡಿ.",
    },
}

STAGE_GUIDANCE = {
    "seedling": {
        "en": "Check seedling establishment, plant survival and early growth regularly.",
        "kn": "ಸಸಿಗಳ ಸ್ಥಾಪನೆ, ಬದುಕುಳಿಯುವಿಕೆ ಮತ್ತು ಆರಂಭಿಕ ಬೆಳವಣಿಗೆಯನ್ನು ನಿಯಮಿತವಾಗಿ ಪರಿಶೀಲಿಸಿ.",
    },
    "vegetative": {
        "en": "Monitor leaf growth, plant vigour and soil moisture during vegetative growth.",
        "kn": "ಸಸ್ಯಕ ಬೆಳವಣಿಗೆಯ ಸಮಯದಲ್ಲಿ ಎಲೆಗಳ ಬೆಳವಣಿಗೆ, ಗಿಡದ ಆರೋಗ್ಯ ಮತ್ತು ಮಣ್ಣಿನ ತೇವಾಂಶವನ್ನು ಗಮನಿಸಿ.",
    },
    "flowering": {
        "en": "Monitor flowering and check whether plants show heat, moisture or pest stress.",
        "kn": "ಹೂ ಬಿಡುವ ಹಂತವನ್ನು ಗಮನಿಸಿ. ಬಿಸಿ, ತೇವಾಂಶ ಅಥವಾ ಕೀಟಗಳಿಂದ ಗಿಡಗಳಿಗೆ ಒತ್ತಡ ಉಂಟಾಗಿದೆಯೇ ಪರಿಶೀಲಿಸಿ.",
    },
    "fruiting": {
        "en": "Inspect developing fruits regularly and monitor plant health and soil moisture.",
        "kn": "ಬೆಳೆಯುತ್ತಿರುವ ಹಣ್ಣುಗಳನ್ನು ನಿಯಮಿತವಾಗಿ ಪರಿಶೀಲಿಸಿ. ಗಿಡದ ಆರೋಗ್ಯ ಮತ್ತು ಮಣ್ಣಿನ ತೇವಾಂಶವನ್ನು ಗಮನಿಸಿ.",
    },
    "pegging": {
        "en": "For groundnut, monitor pegging and avoid unnecessary disturbance of the soil around plants.",
        "kn": "ಕಡಲೆಕಾಯಿಯಲ್ಲಿ ಕಾಯಿ ಕಟ್ಟುವ ಹಂತವನ್ನು ಗಮನಿಸಿ. ಗಿಡಗಳ ಸುತ್ತಲಿನ ಮಣ್ಣನ್ನು ಅನಗತ್ಯವಾಗಿ ಅಲುಗಾಡಿಸಬೇಡಿ.",
    },
    "pod_development": {
        "en": "For groundnut, monitor crop condition during pod development and avoid unnecessary soil disturbance.",
        "kn": "ಕಡಲೆಕಾಯಿಯಲ್ಲಿ ಕಾಯಿ ಬೆಳೆಯುವ ಹಂತದಲ್ಲಿ ಬೆಳೆಯ ಸ್ಥಿತಿಯನ್ನು ಗಮನಿಸಿ. ಮಣ್ಣನ್ನು ಅನಗತ್ಯವಾಗಿ ಅಲುಗಾಡಿಸಬೇಡಿ.",
    },
    "maturity": {
        "en": "Monitor crop maturity and follow locally recommended harvest indicators for this crop.",
        "kn": "ಬೆಳೆಯ ಪಕ್ವತೆಯನ್ನು ಗಮನಿಸಿ. ಈ ಬೆಳೆಗೆ ಸ್ಥಳೀಯವಾಗಿ ಶಿಫಾರಸು ಮಾಡಿದ ಕೊಯ್ಲಿನ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.",
    },
}

MESSAGES = {
    "crop_monitoring": {
        "title": {
            "en": "Monitor crop health",
            "kn": "ಬೆಳೆಯ ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸಿ",
        },
        "reason": {
            "en": "Regular inspection helps identify visible changes early. This is not a disease diagnosis.",
            "kn": "ನಿಯಮಿತ ಪರಿಶೀಲನೆಯಿಂದ ಬೆಳೆಯಲ್ಲಿನ ಬದಲಾವಣೆಗಳನ್ನು ಆರಂಭದಲ್ಲೇ ಗುರುತಿಸಲು ಸಹಾಯವಾಗುತ್ತದೆ. ಇದು ರೋಗದ ನಿರ್ಣಯವಲ್ಲ.",
        },
    },
    "stage": {
        "title": {
            "en": "Growth-stage guidance",
            "kn": "ಬೆಳವಣಿಗೆಯ ಹಂತದ ಮಾರ್ಗದರ್ಶನ",
        },
    },
    "soil_test": {
        "title": {
            "en": "Get a soil test",
            "kn": "ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ ಮಾಡಿಸಿ",
        },
        "reason": {
            "en": "One or more soil nutrient values are missing. Use a soil laboratory report before deciding fertilizer type or quantity.",
            "kn": "ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ಮಣ್ಣಿನ ಪೋಷಕಾಂಶಗಳ ಮೌಲ್ಯಗಳು ಲಭ್ಯವಿಲ್ಲ. ರಸಗೊಬ್ಬರದ ವಿಧ ಅಥವಾ ಪ್ರಮಾಣ ನಿರ್ಧರಿಸುವ ಮೊದಲು ಮಣ್ಣಿನ ಪ್ರಯೋಗಾಲಯದ ವರದಿಯನ್ನು ಪಡೆಯಿರಿ.",
        },
    },
    "ph_check": {
        "title": {
            "en": "Review soil pH with an expert",
            "kn": "ಮಣ್ಣಿನ pH ಮೌಲ್ಯವನ್ನು ತಜ್ಞರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ",
        },
        "reason": {
            "en": "The supplied pH is outside the broad screening range of 5.5 to 7.5. This is not a crop-specific diagnosis. Confirm with a soil laboratory and local agricultural expert.",
            "kn": "ನೀಡಿರುವ pH ಮೌಲ್ಯವು 5.5 ರಿಂದ 7.5 ರ ಸಾಮಾನ್ಯ ಪರಿಶೀಲನಾ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿದೆ. ಇದು ಬೆಳೆಗೆ ನಿರ್ದಿಷ್ಟವಾದ ನಿರ್ಣಯವಲ್ಲ. ಮಣ್ಣಿನ ಪ್ರಯೋಗಾಲಯ ಮತ್ತು ಸ್ಥಳೀಯ ಕೃಷಿ ತಜ್ಞರೊಂದಿಗೆ ದೃಢೀಕರಿಸಿ.",
        },
    },
    "high_humidity": {
        "title": {
            "en": "Monitor for moisture-related crop problems",
            "kn": "ಹೆಚ್ಚಿನ ತೇವಾಂಶದಿಂದ ಉಂಟಾಗುವ ಸಮಸ್ಯೆಗಳನ್ನು ಗಮನಿಸಿ",
        },
        "reason": {
            "en": "Reported humidity is high. Check leaves and stems for spots or unusual growth. Humidity alone does not confirm a disease.",
            "kn": "ವರದಿಯಾದ ಗಾಳಿಯ ತೇವಾಂಶ ಹೆಚ್ಚಾಗಿದೆ. ಎಲೆಗಳು ಮತ್ತು ಕಾಂಡಗಳಲ್ಲಿ ಕಲೆಗಳು ಅಥವಾ ಅಸಾಮಾನ್ಯ ಬೆಳವಣಿಗೆ ಇದೆಯೇ ಪರಿಶೀಲಿಸಿ. ತೇವಾಂಶ ಮಾತ್ರದಿಂದ ರೋಗವನ್ನು ಖಚಿತಪಡಿಸಲಾಗುವುದಿಲ್ಲ.",
        },
    },
    "high_temperature": {
        "title": {
            "en": "Watch for heat and moisture stress",
            "kn": "ಬಿಸಿ ಮತ್ತು ತೇವಾಂಶದ ಒತ್ತಡವನ್ನು ಗಮನಿಸಿ",
        },
        "reason": {
            "en": "Reported temperature is high. Check soil moisture and plants during cooler parts of the day. Follow local irrigation guidance.",
            "kn": "ವರದಿಯಾದ ತಾಪಮಾನ ಹೆಚ್ಚಾಗಿದೆ. ದಿನದ ತಂಪಾದ ಸಮಯದಲ್ಲಿ ಮಣ್ಣಿನ ತೇವಾಂಶ ಮತ್ತು ಗಿಡಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಸ್ಥಳೀಯ ನೀರಾವರಿ ಸಲಹೆಯನ್ನು ಅನುಸರಿಸಿ.",
        },
    },
    "low_humidity": {
        "title": {
            "en": "Check soil moisture",
            "kn": "ಮಣ್ಣಿನ ತೇವಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಿ",
        },
        "reason": {
            "en": "Reported humidity is low. Check actual soil moisture and crop condition before adjusting irrigation.",
            "kn": "ವರದಿಯಾದ ಗಾಳಿಯ ತೇವಾಂಶ ಕಡಿಮೆಯಾಗಿದೆ. ನೀರಾವರಿಯಲ್ಲಿ ಬದಲಾವಣೆ ಮಾಡುವ ಮೊದಲು ಮಣ್ಣಿನ ನಿಜವಾದ ತೇವಾಂಶ ಮತ್ತು ಬೆಳೆಯ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ.",
        },
    },
    "missing_weather": {
        "title": {
            "en": "Weather information unavailable",
            "kn": "ಹವಾಮಾನ ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ",
        },
        "reason": {
            "en": "No weather values were supplied. Weather-based advice has not been generated.",
            "kn": "ಹವಾಮಾನ ಮೌಲ್ಯಗಳನ್ನು ನೀಡಲಾಗಿಲ್ಲ. ಹವಾಮಾನ ಆಧಾರಿತ ಸಲಹೆ ನೀಡಲಾಗಿಲ್ಲ.",
        },
    },
}


def make_recommendation(key, language, priority):
    message = MESSAGES[key]

    return {
        "priority": priority,
        "title": message["title"][language],
        "reason": message["reason"][language],
    }


def generate_recommendations(
    crop: str,
    growth_stage: str,
    language: Language = "en",
    soil_ph: float | None = None,
    soil_n: float | None = None,
    soil_p: float | None = None,
    soil_k: float | None = None,
    temperature: float | None = None,
    humidity: float | None = None,
):
    crop = crop.strip().lower()
    stage = growth_stage.strip().lower().replace(" ", "_")

    if crop not in CROP_GUIDANCE:
        raise ValueError("Unsupported crop.")

    if language not in ("en", "kn"):
        raise ValueError("Language must be 'en' or 'kn'.")

    recommendations = []
    needs_expert_review = False

    # Crop-specific monitoring
    recommendations.append({
        "priority": "medium",
        "title": MESSAGES["crop_monitoring"]["title"][language],
        "reason": (
            CROP_GUIDANCE[crop][language]
            + " "
            + MESSAGES["crop_monitoring"]["reason"][language]
        ),
    })

    # Growth-stage guidance
    if stage in STAGE_GUIDANCE:
        if stage in ("pegging", "pod_development") and crop != "groundnut":
            pass
        else:
            recommendations.append({
                "priority": "medium",
                "title": MESSAGES["stage"]["title"][language],
                "reason": STAGE_GUIDANCE[stage][language],
            })

    # Soil nutrient information
    if soil_n is None or soil_p is None or soil_k is None:
        recommendations.append(
            make_recommendation("soil_test", language, "medium")
        )

    # Broad pH screening, not crop-specific diagnosis
    if soil_ph is not None and (soil_ph < 5.5 or soil_ph > 7.5):
        recommendations.append(
            make_recommendation("ph_check", language, "high")
        )
        needs_expert_review = True

    # Weather-based guidance only when values are supplied
    if temperature is None and humidity is None:
        recommendations.append(
            make_recommendation("missing_weather", language, "low")
        )
    else:
        if humidity is not None and humidity >= 80:
            recommendations.append(
                make_recommendation("high_humidity", language, "medium")
            )
            needs_expert_review = True

        if temperature is not None and temperature >= 35:
            recommendations.append(
                make_recommendation("high_temperature", language, "high")
            )
            needs_expert_review = True

        if humidity is not None and humidity <= 35:
            recommendations.append(
                make_recommendation("low_humidity", language, "medium")
            )

    return {
        "recommendations": recommendations,
        "needs_expert_review": needs_expert_review,
    }
