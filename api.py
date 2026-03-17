# api.py
from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import Optional
from predict import predict_future  # your upgraded predict.py

app = FastAPI(
    title="Energy Demand Forecast API",
    description="API for predicting future energy consumption with peak day and recommendations",
    version="1.0.0"
)

# Optional request model (you can use query params directly)
class ForecastRequest(BaseModel):
    days: Optional[int] = 7
    start_date: Optional[str] = "2026-03-18"

@app.get("/forecast", summary="Get future energy forecast")
def get_forecast(
    days: int = Query(7, description="Number of future days to forecast"),
    start_date: str = Query("2026-03-18", description="Start date in YYYY-MM-DD or 'today'")
):
    """
    Returns forecasted electricity consumption, peak day info, and recommendations.
    """
    result = predict_future(days=days, start_date=start_date)
    return result