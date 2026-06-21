import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from predict import FingerprintPredictor
from fastapi.middleware.cors import CORSMiddleware
import traceback

app = FastAPI(title="Fingerprint Biometric Classifier API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "final_weights.h5")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Initialize the predictor globally so weights load once on startup
print("Loading Custom 4-Block CNN Weights...")
try:
    predictor = FingerprintPredictor(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Failed to load model: {e}")
    predictor = None


@app.get("/")
async def root():
    """Serves the frontend UI."""
    index_path = os.path.join(ASSETS_DIR, "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        return HTMLResponse(content=html_content)
    return {"message": "API is running. (Assets/index.html not found)"}


@app.post("/predict")
async def predict_fingerprint(file: UploadFile = File(...)):
    """Accepts an image and returns the biometric identity."""
    if predictor is None:
        raise HTTPException(status_code=500, detail="Model failed to initialize on server start.")
    
    try:
        image_bytes = await file.read()
        result = predictor.predict(image_bytes)
        return result
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=f"Error processing image: {str(e)}")
