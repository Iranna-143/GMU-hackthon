
import { useRef, useState } from "react";
import {
  Leaf,
  Upload,
  ImagePlus,
  X,
  CloudSun,
  Droplets,
  ThermometerSun,
  FlaskConical,
  Sprout,
  ScanSearch,
  History,
  ShieldCheck,
  AlertTriangle,
  CheckCircle2,
  LoaderCircle,
  Languages,
  MapPin,
  RotateCcw,
  Activity,
  Menu,
  ChevronDown,
} from "lucide-react";
import "./App.css";

const API_URL = "http://localhost:5000/api/analyze";

const translations = {
  en: {
    brand: "FasalDrishti",
    tagline: "Smart farming. Healthier crops.",
    dashboard: "Dashboard",
    scanHistory: "Scan History",
    welcome: "Welcome to FasalDrishti",
    subtitle: "Your intelligent farming assistant. Monitor crop health and make better farming decisions.",
    cropHealth: "Crop Health Analysis",
    uploadTitle: "Upload a leaf image",
    uploadText: "Drag and drop your image here, or browse files",
    uploadHint: "Supported formats: JPG, JPEG, PNG, WEBP",
    chooseImage: "Choose Image",
    removeImage: "Remove image",
    crop: "Select Crop",
    growthStage: "Growth Stage",
    pincode: "PIN Code",
    soilDetails: "Soil Information",
    soilHint: "Optional: Enter values from your soil-test report.",
    soilPh: "Soil pH",
    nitrogen: "Nitrogen (N)",
    phosphorus: "Phosphorus (P)",
    potassium: "Potassium (K)",
    analyse: "Analyze Crop",
    analyzing: "Analyzing your crop...",
    weather: "Weather Information",
    temperature: "Temperature",
    humidity: "Humidity",
    weatherHint: "Weather data will appear after analysis.",
    results: "Analysis Results",
    noResults: "Upload a leaf image and analyze your crop to see results.",
    disease: "Detected Condition",
    confidence: "Confidence",
    recommendations: "Farming Recommendations",
    noRecommendations: "No recommendations available.",
    expertReview: "Expert Review",
    expertNeeded: "Expert review recommended",
    expertNotNeeded: "No expert review requested",
    high: "High Priority",
    medium: "Medium Priority",
    low: "Low Priority",
    history: "Recent Scans",
    noHistory: "Your completed scans will appear here.",
    clearHistory: "Clear History",
    errorImage: "Please select a leaf image first.",
    errorType: "Please upload a valid image file.",
    errorCrop: "Please select a crop.",
    errorApi: "Unable to connect to the analysis server. Please check whether the backend is running.",
    errorResponse: "The server returned an unexpected response.",
    success: "Analysis completed successfully.",
    footer: "Empowering farmers with intelligent crop insights.",
    tomato: "Tomato",
    rice: "Rice",
    maize: "Maize",
    cotton: "Cotton",
    chilli: "Chilli",
    brinjal: "Brinjal",
    peanuts: "Peanuts",
    other: "Other",
    seedling: "Seedling",
    vegetative: "Vegetative",
    flowering: "Flowering",
    fruiting: "Fruiting",
    maturity: "Maturity",
    language: "Language",
  },
  kn: {
    brand: "ಫಸಲ್ ದೃಷ್ಟಿ",
    tagline: "ಸ್ಮಾರ್ಟ್ ಕೃಷಿ. ಆರೋಗ್ಯಕರ ಬೆಳೆಗಳು.",
    dashboard: "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
    scanHistory: "ಸ್ಕ್ಯಾನ್ ಇತಿಹಾಸ",
    welcome: "ಫಸಲ್ ದೃಷ್ಟಿಗೆ ಸ್ವಾಗತ",
    subtitle: "ನಿಮ್ಮ ಬುದ್ಧಿವಂತ ಕೃಷಿ ಸಹಾಯಕ. ಬೆಳೆ ಆರೋಗ್ಯವನ್ನು ಗಮನಿಸಿ ಮತ್ತು ಉತ್ತಮ ಕೃಷಿ ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ.",
    cropHealth: "ಬೆಳೆ ಆರೋಗ್ಯ ವಿಶ್ಲೇಷಣೆ",
    uploadTitle: "ಎಲೆಯ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
    uploadText: "ನಿಮ್ಮ ಚಿತ್ರವನ್ನು ಇಲ್ಲಿ ಹಾಕಿ ಅಥವಾ ಫೈಲ್ ಆಯ್ಕೆಮಾಡಿ",
    uploadHint: "ಬೆಂಬಲಿತ ಫಾರ್ಮ್ಯಾಟ್‌ಗಳು: JPG, JPEG, PNG, WEBP",
    chooseImage: "ಚಿತ್ರ ಆಯ್ಕೆಮಾಡಿ",
    removeImage: "ಚಿತ್ರ ತೆಗೆದುಹಾಕಿ",
    crop: "ಬೆಳೆ ಆಯ್ಕೆಮಾಡಿ",
    growthStage: "ಬೆಳವಣಿಗೆಯ ಹಂತ",
    pincode: "ಪಿನ್ ಕೋಡ್",
    soilDetails: "ಮಣ್ಣಿನ ಮಾಹಿತಿ",
    soilHint: "ಐಚ್ಛಿಕ: ಮಣ್ಣಿನ ಪರೀಕ್ಷಾ ವರದಿಯ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.",
    soilPh: "ಮಣ್ಣಿನ pH",
    nitrogen: "ಸಾರಜನಕ (N)",
    phosphorus: "ರಂಜಕ (P)",
    potassium: "ಪೊಟ್ಯಾಸಿಯಮ್ (K)",
    analyse: "ಬೆಳೆ ವಿಶ್ಲೇಷಿಸಿ",
    analyzing: "ನಿಮ್ಮ ಬೆಳೆಯನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗುತ್ತಿದೆ...",
    weather: "ಹವಾಮಾನ ಮಾಹಿತಿ",
    temperature: "ತಾಪಮಾನ",
    humidity: "ಆರ್ದ್ರತೆ",
    weatherHint: "ವಿಶ್ಲೇಷಣೆಯ ನಂತರ ಹವಾಮಾನ ಮಾಹಿತಿ ಕಾಣಿಸುತ್ತದೆ.",
    results: "ವಿಶ್ಲೇಷಣೆಯ ಫಲಿತಾಂಶಗಳು",
    noResults: "ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಲು ಎಲೆಯ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
    disease: "ಪತ್ತೆಯಾದ ಸ್ಥಿತಿ",
    confidence: "ವಿಶ್ವಾಸಾರ್ಹತೆ",
    recommendations: "ಕೃಷಿ ಸಲಹೆಗಳು",
    noRecommendations: "ಯಾವುದೇ ಸಲಹೆಗಳು ಲಭ್ಯವಿಲ್ಲ.",
    expertReview: "ತಜ್ಞರ ಪರಿಶೀಲನೆ",
    expertNeeded: "ತಜ್ಞರ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ",
    expertNotNeeded: "ತಜ್ಞರ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿಲ್ಲ ಎಂದು ಸೂಚಿಸಲಾಗಿದೆ",
    high: "ಹೆಚ್ಚಿನ ಆದ್ಯತೆ",
    medium: "ಮಧ್ಯಮ ಆದ್ಯತೆ",
    low: "ಕಡಿಮೆ ಆದ್ಯತೆ",
    history: "ಇತ್ತೀಚಿನ ಸ್ಕ್ಯಾನ್‌ಗಳು",
    noHistory: "ನಿಮ್ಮ ಪೂರ್ಣಗೊಂಡ ಸ್ಕ್ಯಾನ್‌ಗಳು ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ.",
    clearHistory: "ಇತಿಹಾಸ ತೆರವುಗೊಳಿಸಿ",
    errorImage: "ದಯವಿಟ್ಟು ಮೊದಲು ಎಲೆಯ ಚಿತ್ರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
    errorType: "ದಯವಿಟ್ಟು ಮಾನ್ಯವಾದ ಚಿತ್ರ ಫೈಲ್ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
    errorCrop: "ದಯವಿಟ್ಟು ಬೆಳೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
    errorApi: "ವಿಶ್ಲೇಷಣೆ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಬ್ಯಾಕೆಂಡ್ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.",
    errorResponse: "ಸರ್ವರ್‌ನಿಂದ ಅನಿರೀಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆ ಬಂದಿದೆ.",
    success: "ವಿಶ್ಲೇಷಣೆ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿದೆ.",
    footer: "ಬುದ್ಧಿವಂತ ಬೆಳೆ ಮಾಹಿತಿಯ ಮೂಲಕ ರೈತರ ಸಬಲೀಕರಣ.",
    tomato: "ಟೊಮೆಟೊ",
    rice: "ಭತ್ತ",
    maize: "ಮೆಕ್ಕೆಜೋಳ",
    cotton: "ಹತ್ತಿ",
    chilli: "ಮೆಣಸಿನಕಾಯಿ",
    brinjal: "ಬದನೆಕಾಯಿ",
    peanuts: "ಕಡಲೆಕಾಯಿ",
    other: "ಇತರೆ",
    seedling: "ಸಸಿ ಹಂತ",
    vegetative: "ಸಸ್ಯಕ ಬೆಳವಣಿಗೆ",
    flowering: "ಹೂ ಬಿಡುವ ಹಂತ",
    fruiting: "ಹಣ್ಣು ಬಿಡುವ ಹಂತ",
    maturity: "ಪಕ್ವ ಹಂತ",
    language: "ಭಾಷೆ",
  },
};

const cropOptions = [
  { value: "Tomato", key: "tomato" },
  { value: "Rice", key: "rice" },
  { value: "Maize", key: "maize" },
  { value: "Cotton", key: "cotton" },
  { value: "Chilli", key: "chilli" },
  { value: "Brinjal", key: "brinjal" },
  { value: "Peanuts", key: "peanuts" },
  { value: "Other", key: "other" },
];

const growthOptions = [
  { value: "Seedling", key: "seedling" },
  { value: "Vegetative", key: "vegetative" },
  { value: "Flowering", key: "flowering" },
  { value: "Fruiting", key: "fruiting" },
  { value: "Maturity", key: "maturity" },
];

function formatConfidence(value) {
  const number = Number(value);
  if (!Number.isFinite(number)) return "—";
  return `${Math.round(number <= 1 ? number * 100 : number)}%`;
}

export default function App() {
  const [language, setLanguage] = useState("en");
  const [crop, setCrop] = useState("Tomato");
  const [growthStage, setGrowthStage] = useState("Flowering");
  const [pincode, setPincode] = useState("");
  const [soilPh, setSoilPh] = useState("");
  const [soilN, setSoilN] = useState("");
  const [soilP, setSoilP] = useState("");
  const [soilK, setSoilK] = useState("");
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState("");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [mobileMenu, setMobileMenu] = useState(false);
  const fileInputRef = useRef(null);

  const t = translations[language];

  function handleImageChange(event) {
    const file = event.target.files?.[0];
    setError("");
    setSuccess("");

    if (!file) return;

    if (!file.type.startsWith("image/")) {
      setError(t.errorType);
      event.target.value = "";
      return;
    }

    if (preview) URL.revokeObjectURL(preview);

    setImage(file);
    setPreview(URL.createObjectURL(file));
    setResult(null);
  }

  function removeImage() {
    if (preview) URL.revokeObjectURL(preview);
    setImage(null);
    setPreview("");
    if (fileInputRef.current) fileInputRef.current.value = "";
  }

  async function handleAnalyze(event) {
    event.preventDefault();
    setError("");
    setSuccess("");

    if (!image) {
      setError(t.errorImage);
      return;
    }

    if (!crop) {
      setError(t.errorCrop);
      return;
    }

    const formData = new FormData();
    formData.append("image", image);
    formData.append("crop", crop);
    formData.append("growth_stage", growthStage);
    formData.append("language", language);

    if (pincode.trim()) formData.append("pincode", pincode.trim());
    if (soilPh !== "") formData.append("soil_ph", soilPh);
    if (soilN !== "") formData.append("soil_n", soilN);
    if (soilP !== "") formData.append("soil_p", soilP);
    if (soilK !== "") formData.append("soil_k", soilK);

    setLoading(true);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data = await response.json();

      if (!data || !data.prediction) {
        throw new Error("Invalid response");
      }

      setResult(data);
      setSuccess(t.success);

      const newScan = {
        id: Date.now(),
        crop,
        growthStage,
        label: data.prediction.label ?? "Unknown",
        confidence: formatConfidence(data.prediction.confidence),
        date: new Date().toLocaleString(),
      };

      setHistory((previous) => [newScan, ...previous].slice(0, 10));
    } catch (err) {
      console.error("Analysis error:", err);
      setError(
        err.message === "Invalid response" ? t.errorResponse : t.errorApi
      );
    } finally {
      setLoading(false);
    }
  }

  function clearHistory() {
    setHistory([]);
  }

  function priorityLabel(priority) {
    const value = String(priority || "").toLowerCase();
    if (value === "high") return t.high;
    if (value === "medium") return t.medium;
    if (value === "low") return t.low;
    return priority || "";
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand">
          <div className="brand-icon">
            <Leaf size={25} />
          </div>
          <div>
            <h1>{t.brand}</h1>
            <p>{t.tagline}</p>
          </div>
        </div>

        <button
          className="mobile-menu-button"
          onClick={() => setMobileMenu(!mobileMenu)}
          aria-label="Toggle menu"
          type="button"
        >
          <Menu size={23} />
        </button>

        <nav className={`top-navigation ${mobileMenu ? "mobile-open" : ""}`}>
          <a href="#dashboard" onClick={() => setMobileMenu(false)}>
            <Activity size={17} /> {t.dashboard}
          </a>
          <a href="#history" onClick={() => setMobileMenu(false)}>
            <History size={17} /> {t.scanHistory}
          </a>
        </nav>

        <div className="language-control">
          <Languages size={18} />
          <span>{t.language}</span>
          <select
            value={language}
            onChange={(event) => setLanguage(event.target.value)}
            aria-label="Select language"
          >
            <option value="en">English</option>
            <option value="kn">ಕನ್ನಡ</option>
          </select>
          <ChevronDown size={15} className="language-chevron" />
        </div>
      </header>

      <main id="dashboard" className="main-content">
        <section className="welcome-section">
          <div className="welcome-copy">
            <span className="eyebrow">
              <Sprout size={16} /> FARM INTELLIGENCE PLATFORM
            </span>
            <h2>{t.welcome}</h2>
            <p>{t.subtitle}</p>
          </div>
          <div className="welcome-art">
            <div className="art-circle">
              <Sprout size={75} strokeWidth={1.2} />
            </div>
            <span className="floating-leaf leaf-one"><Leaf size={25} /></span>
            <span className="floating-leaf leaf-two"><Leaf size={18} /></span>
          </div>
        </section>

        <section className="dashboard-grid">
          <div className="panel analysis-panel">
            <div className="section-heading">
              <div className="heading-icon"><ScanSearch size={21} /></div>
              <div>
                <h3>{t.cropHealth}</h3>
                <p>AI-powered leaf disease detection</p>
              </div>
            </div>

            <form onSubmit={handleAnalyze}>
              <div className="upload-area">
                {preview ? (
                  <div className="image-preview-container">
                    <img src={preview} alt="Selected crop leaf" className="image-preview" />
                    <button
                      className="remove-image-button"
                      type="button"
                      onClick={removeImage}
                      aria-label={t.removeImage}
                    >
                      <X size={17} />
                    </button>
                    <div className="image-selected-label">
                      <CheckCircle2 size={16} /> {image?.name}
                    </div>
                  </div>
                ) : (
                  <div className="upload-placeholder">
                    <div className="upload-icon"><ImagePlus size={32} /></div>
                    <h4>{t.uploadTitle}</h4>
                    <p>{t.uploadText}</p>
                    <span>{t.uploadHint}</span>
                    <button
                      type="button"
                      className="secondary-button"
                      onClick={() => fileInputRef.current?.click()}
                    >
                      <Upload size={17} /> {t.chooseImage}
                    </button>
                  </div>
                )}
                <input
                  ref={fileInputRef}
                  type="file"
                  accept="image/jpeg,image/png,image/webp"
                  onChange={handleImageChange}
                  hidden
                />
              </div>

              {preview && (
                <button
                  type="button"
                  className="change-image-link"
                  onClick={() => fileInputRef.current?.click()}
                >
                  <ImagePlus size={16} /> {t.chooseImage}
                </button>
              )}

              <div className="form-grid">
                <div className="form-field">
                  <label htmlFor="crop">{t.crop}</label>
                  <select id="crop" value={crop} onChange={(e) => setCrop(e.target.value)}>
                    {cropOptions.map((option) => (
                      <option key={option.value} value={option.value}>
                        {t[option.key]}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="form-field">
                  <label htmlFor="growth">{t.growthStage}</label>
                  <select
                    id="growth"
                    value={growthStage}
                    onChange={(e) => setGrowthStage(e.target.value)}
                  >
                    {growthOptions.map((option) => (
                      <option key={option.value} value={option.value}>
                        {t[option.key]}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="form-field full-width">
                  <label htmlFor="pincode">
                    <MapPin size={15} /> {t.pincode}
                  </label>
                  <input
                    id="pincode"
                    type="text"
                    inputMode="numeric"
                    maxLength={6}
                    placeholder="e.g. 580001"
                    value={pincode}
                    onChange={(e) => setPincode(e.target.value.replace(/\D/g, ""))}
                  />
                </div>
              </div>

              <div className="soil-heading">
                <div className="soil-heading-icon"><FlaskConical size={19} /></div>
                <div>
                  <h4>{t.soilDetails}</h4>
                  <p>{t.soilHint}</p>
                </div>
              </div>

              <div className="form-grid soil-grid">
                <div className="form-field">
                  <label htmlFor="soilPh">{t.soilPh}</label>
                  <input id="soilPh" type="number" min="0" max="14" step="0.1" placeholder="6.5" value={soilPh} onChange={(e) => setSoilPh(e.target.value)} />
                </div>
                <div className="form-field">
                  <label htmlFor="soilN">{t.nitrogen}</label>
                  <input id="soilN" type="number" min="0" placeholder="N value" value={soilN} onChange={(e) => setSoilN(e.target.value)} />
                </div>
                <div className="form-field">
                  <label htmlFor="soilP">{t.phosphorus}</label>
                  <input id="soilP" type="number" min="0" placeholder="P value" value={soilP} onChange={(e) => setSoilP(e.target.value)} />
                </div>
                <div className="form-field">
                  <label htmlFor="soilK">{t.potassium}</label>
                  <input id="soilK" type="number" min="0" placeholder="K value" value={soilK} onChange={(e) => setSoilK(e.target.value)} />
                </div>
              </div>

              {error && (
                <div className="alert-message error-message">
                  <AlertTriangle size={18} /> {error}
                </div>
              )}

              {success && (
                <div className="alert-message success-message">
                  <CheckCircle2 size={18} /> {success}
                </div>
              )}

              <button className="analyze-button" type="submit" disabled={loading}>
                {loading ? (
                  <>
                    <LoaderCircle className="spin" size={19} /> {t.analyzing}
                  </>
                ) : (
                  <>
                    <ScanSearch size={19} /> {t.analyse}
                  </>
                )}
              </button>
            </form>
          </div>

          <div className="right-column">
            <section className="panel weather-panel">
              <div className="section-heading">
                <div className="heading-icon weather-icon"><CloudSun size={21} /></div>
                <div>
                  <h3>{t.weather}</h3>
                  <p>{pincode ? `PIN: ${pincode}` : t.weatherHint}</p>
                </div>
              </div>

              {result?.weather ? (
                <div className="weather-data">
                  <div className="weather-stat">
                    <ThermometerSun size={25} />
                    <div>
                      <strong>{result.weather.temperature ?? "—"}°C</strong>
                      <span>{t.temperature}</span>
                    </div>
                  </div>
                  <div className="weather-stat">
                    <Droplets size={25} />
                    <div>
                      <strong>{result.weather.humidity ?? "—"}%</strong>
                      <span>{t.humidity}</span>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="weather-empty">
                  <CloudSun size={40} />
                  <p>{t.weatherHint}</p>
                </div>
              )}
            </section>

            <section className="panel results-panel">
              <div className="section-heading">
                <div className="heading-icon result-icon"><Activity size={21} /></div>
                <div>
                  <h3>{t.results}</h3>
                  <p>Crop diagnosis overview</p>
                </div>
              </div>

              {result ? (
                <>
                  <div className="diagnosis-card">
                    <span className="result-label">{t.disease}</span>
                    <h4>{result.prediction?.label ?? "Unknown"}</h4>
                    <div className="confidence-row">
                      <span>{t.confidence}</span>
                      <strong>{formatConfidence(result.prediction?.confidence)}</strong>
                    </div>
                    <div className="confidence-track">
                      <div
                        className="confidence-fill"
                        style={{
                          width: `${Math.min(
                            100,
                            Math.max(
                              0,
                              Number(result.prediction?.confidence) <= 1
                                ? Number(result.prediction?.confidence) * 100
                                : Number(result.prediction?.confidence)
                            )
                          )}%`,
                        }}
                      />
                    </div>
                  </div>

                  <div className={`expert-status ${result.needs_expert_review ? "expert-warning" : "expert-ok"}`}>
                    {result.needs_expert_review ? <AlertTriangle size={19} /> : <ShieldCheck size={19} />}
                    <span>{result.needs_expert_review ? t.expertNeeded : t.expertNotNeeded}</span>
                  </div>
                </>
              ) : (
                <div className="empty-results">
                  <div className="empty-result-icon"><ScanSearch size={34} /></div>
                  <p>{t.noResults}</p>
                </div>
              )}
            </section>

            <section className="panel recommendations-panel">
              <div className="section-heading">
                <div className="heading-icon recommendation-icon"><Sprout size={21} /></div>
                <div>
                  <h3>{t.recommendations}</h3>
                  <p>Actions based on the analysis</p>
                </div>
              </div>

              {result?.recommendations?.length ? (
                <div className="recommendation-list">
                  {result.recommendations.map((item, index) => (
                    <div className="recommendation-item" key={index}>
                      <div className={`priority-dot priority-${String(item.priority || "low").toLowerCase()}`} />
                      <div className="recommendation-content">
                        <div className="recommendation-title-row">
                          <h4>{item.title}</h4>
                          <span className={`priority-tag priority-tag-${String(item.priority || "low").toLowerCase()}`}>
                            {priorityLabel(item.priority)}
                          </span>
                        </div>
                        <p>{item.reason}</p>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="recommendations-empty">
                  <Sprout size={32} />
                  <p>{result ? t.noRecommendations : t.noResults}</p>
                </div>
              )}
            </section>
          </div>
        </section>

        <section id="history" className="panel history-panel">
          <div className="history-header">
            <div className="section-heading">
              <div className="heading-icon history-icon"><History size={21} /></div>
              <div>
                <h3>{t.history}</h3>
                <p>{history.length} {history.length === 1 ? "scan" : "scans"}</p>
              </div>
            </div>
            {history.length > 0 && (
              <button className="clear-history-button" type="button" onClick={clearHistory}>
                <RotateCcw size={15} /> {t.clearHistory}
              </button>
            )}
          </div>

          {history.length > 0 ? (
            <div className="history-list">
              {history.map((scan) => (
                <div className="history-item" key={scan.id}>
                  <div className="history-crop-icon"><Leaf size={21} /></div>
                  <div className="history-info">
                    <strong>{scan.label}</strong>
                    <span>{scan.crop} · {scan.growthStage}</span>
                  </div>
                  <div className="history-confidence">
                    <strong>{scan.confidence}</strong>
                    <span>{t.confidence}</span>
                  </div>
                  <div className="history-date">{scan.date}</div>
                </div>
              ))}
            </div>
          ) : (
            <div className="history-empty">
              <History size={35} />
              <p>{t.noHistory}</p>
            </div>
          )}
        </section>

        <footer className="footer">
          <div className="footer-brand"><Leaf size={19} /> {t.brand}</div>
          <p>{t.footer}</p>
          <span>FasalDrishti AI · {new Date().getFullYear()}</span>
        </footer>
      </main>
    </div>
  );
}
