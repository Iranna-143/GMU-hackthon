
# FasalDrishti AI – API Contract

## Project Details
- Project: FasalDrishti AI
- Team: 404-Brain Not Found
- Event: CODERUSH 2026
- Domain: AI for Agriculture and Smart Farming

## 1. Main API Endpoint

POST /api/analyze

Content-Type: multipart/form-data

## 2. Request Parameters

| Field | Data Type | Required |
|---|---|---|
| image | File | Yes |
| crop | Text | Yes |
| growth_stage | Text | Yes |
| pincode | Text | No |
| soil_ph | Number | No |
| soil_n | Number | No |
| soil_p | Number | No |
| soil_k | Number | No |
| language | Text | No |

## 3. Language Support

The application supports:

- en – English
- kn – Kannada (ಕನ್ನಡ)

Default language: en

The selected language determines the language of disease labels and recommendation text.

## 4. Expected JSON Response

{
  "prediction": {
    "label": "Disease name",
    "confidence": 0.92
  },
  "weather": {
    "temperature": 28,
    "humidity": 75
  },
  "recommendations": [
    {
      "priority": "high",
      "title": "Example action",
      "reason": "Example explanation"
    }
  ],
  "needs_expert_review": false
}

Note: The above values are illustrative examples, not actual AI predictions.

## 5. API Rules

1. Image is mandatory.
2. Crop and growth stage are mandatory.
3. Soil information is optional.
4. Language defaults to English if omitted.
5. Only en and kn language codes are supported.
6. Confidence must be between 0 and 1.
7. Low-confidence predictions must be flagged for expert review.
8. Missing weather information must not be invented.
9. Missing soil values must not be invented.
10. The successful JSON response structure must remain unchanged.

## 6. Module Responsibilities

### Frontend
- Collect farmer inputs.
- Upload leaf image.
- Send API request.
- Display results.
- Support English and Kannada.

### Backend
- Receive and validate requests.
- Connect AI, weather and soil services.
- Generate recommendations.
- Return the agreed JSON response.

### AI Module
- Load MobileNetV2.
- Process tomato leaf images.
- Predict supported disease classes.
- Return disease label and confidence.
- Handle uncertain predictions.
- Support English and Kannada labels.

## 7. Integration Rules

- All developers must follow the same API contract.
- Discuss changes before modifying request fields or response keys.
- Do not use fake predictions as real results.
- Test modules before merging.
- Coordinate integration through the integration branch.
