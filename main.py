from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import joblib
import pandas as pd
import os

from db import SessionLocal, UserRecord  # <-- IMPORT DB

app = FastAPI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Model
model_path = os.path.join(os.path.dirname(__file__), "career_pipeline.pkl")
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found: {model_path}")
model = joblib.load(model_path)

@app.get("/", response_class=HTMLResponse)
async def form_page(request: Request):
    return templates.TemplateResponse(request=request, name="form.html")

@app.post("/predict", response_class=HTMLResponse)
async def predict_form(
    request: Request,
    age: int = Form(...),
    programming: str = Form(...),
    math: str = Form(...),
    communication: str = Form(...),
    creativity: str = Form(...),
    interests: str = Form(...),
    study_hours: int = Form(...)
):
    try:
        input_df = pd.DataFrame([{
            "Age": age,
            "Programming_Skills": programming,
            "Math_Skills": math,
            "Communication": communication,
            "Creativity": creativity,
            "Interests": interests,
            "Study_Hours": study_hours
        }])

        prediction = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0]
        labels = model.classes_

        probability_dict = {label: float(prob * 100) for label, prob in zip(labels, proba)}

        # SAVE TO DB
        with SessionLocal() as db:
            new_record = UserRecord(
                age=age,
                programming=programming,
                math=math,
                communication=communication,
                creativity=creativity,
                interests=interests,
                study_hours=study_hours,
                predicted_career=prediction,
                probability_json=str(probability_dict)
            )
            db.add(new_record)
            db.commit()

    except Exception as e:
        prediction = f"Error: {str(e)}"
        probability_dict = {}

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "result": prediction,
            "age": age,
            "programming": programming,
            "math": math,
            "communication": communication,
            "creativity": creativity,
            "interests": interests,
            "study_hours": study_hours,
            "probabilities": probability_dict
        }
    )

@app.post("/predict_api")
async def predict_api(payload: dict):
    try:
        required = [
            "Age", "Programming_Skills", "Math_Skills",
            "Communication", "Creativity", "Interests", "Study_Hours"
        ]

        if not all(field in payload for field in required):
            raise HTTPException(status_code=400, detail=f"Payload must include: {required}")

        input_df = pd.DataFrame([payload])

        prediction = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0]
        labels = model.classes_
        probability_dict = {label: float(prob * 100) for label, prob in zip(labels, proba)}

        return JSONResponse({
            "career": prediction,
            "probabilities": probability_dict
        })

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=int(os.environ.get("PORT", 8000)), reload=True)
