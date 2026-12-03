
# FasalDrishti AI – Integration Testing

**Team:** 404-Brain Not Found  
**Event:** CODERUSH 2026

## 1. Frontend Testing

- [ ] Dashboard loads successfully.
- [ ] Navigation works correctly.
- [ ] Tomato leaf image upload works.
- [ ] Image preview works.
- [ ] Crop selection works.
- [ ] Growth-stage selection works.
- [ ] Soil information form works.
- [ ] English language works.
- [ ] Kannada language works.
- [ ] Backend API connection works.
- [ ] Results display correctly.

## 2. Backend Testing

- [ ] FastAPI server starts successfully.
- [ ] GET /health works.
- [ ] POST /api/analyze works.
- [ ] Image validation works.
- [ ] Required fields are validated.
- [ ] Optional soil fields are handled.
- [ ] CORS is configured correctly.
- [ ] PostgreSQL connection works, if implemented.
- [ ] English and Kannada responses work.

## 3. AI Model Testing

- [ ] MobileNetV2 model loads successfully.
- [ ] Image preprocessing works.
- [ ] Disease prediction works.
- [ ] Confidence score is between 0 and 1.
- [ ] Low-confidence handling works.
- [ ] Invalid images are rejected.
- [ ] English disease labels work.
- [ ] Kannada disease labels work.

## 4. Weather and Soil Testing

- [ ] Weather API returns valid information.
- [ ] Weather API failure is handled.
- [ ] Soil pH validation works.
- [ ] NPK values are validated.
- [ ] Missing soil values are handled safely.

## 5. Complete Integration Testing

- [ ] Frontend communicates with backend.
- [ ] Backend communicates with AI service.
- [ ] Weather service is integrated.
- [ ] Soil information is processed correctly.
- [ ] Recommendations are generated.
- [ ] English workflow works.
- [ ] Kannada workflow works.
- [ ] Low-confidence predictions show expert-review warning.
- [ ] Complete farmer workflow works.

## 6. Test Result Summary

| Module | Status | Remarks |
|---|---|---|
| Frontend | Not Tested | Pending |
| Backend | Not Tested | Pending |
| AI | Not Tested | Pending |
| Weather | Not Tested | Pending |
| Soil | Not Tested | Pending |
| Complete Integration | Not Tested | Pending |

**Note:** Mark tests as completed only after actual execution and verification.


## 7. AI Model Training and Availability

### Dataset Preparation
- [ ] PlantVillage dataset downloaded.
- [ ] Tomato disease classes selected.
- [ ] Class names and class-index mapping verified.
- [ ] Training, validation and test datasets prepared.

### MobileNetV2 Training
- [ ] Pre-trained MobileNetV2 loaded.
- [ ] Image preprocessing verified.
- [ ] Tomato classification layer created.
- [ ] Model training completed.
- [ ] Validation results recorded.
- [ ] Test results recorded.

### Model Files
- [ ] tomato_mobilenetv2.keras saved.
- [ ] class_names.json saved.
- [ ] Model files shared with backend developer.

### Prediction Testing
- [ ] predict_disease(image_bytes) implemented.
- [ ] Actual disease predictions verified.
- [ ] Confidence scores verified.
- [ ] Low-confidence handling tested.
- [ ] Invalid image handling tested.
- [ ] English disease labels tested.
- [ ] Kannada disease labels tested.

### Backend Integration
- [ ] AI module imported successfully into FastAPI.
- [ ] Image upload reaches AI service.
- [ ] Prediction returned in agreed response format.
- [ ] Complete frontend-to-AI workflow tested.

**Current AI Model Status:** Not Started

**Note:** Mark each item only after actual implementation and testing.

