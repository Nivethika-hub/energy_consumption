🌍 Energy Demand Forecast API

📌 Overview
This project is a machine learning-based API that predicts electricity consumption for the next N days using a trained Prophet model.

It provides:

* Forecast Table (Predicted, Lower & Upper Bounds)
* Peak Day (Highest predicted consumption with advisory message)
* Recommendations (Actionable insights for energy saving and grid management)

⚙️ How to Run the Project

1. Install Dependencies

```bash
pip install -r requirements.txt
```

2. Start the Server

```bash
uvicorn api:app --reload
```

3. Open in Browser
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

🚀 API Endpoint

🔹 GET /forecast
This endpoint predicts future electricity consumption based on number of days and start date.

📥 Request Parameters (Query)

| Parameter  | Type   | Default      | Description                                              |
| ---------- | ------ | ------------ | -------------------------------------------------------- |
| days       | int    | 7            | Number of future days to forecast                        |
| start_date | string | "2026-03-18" | Start date in YYYY-MM-DD or "today" for dynamic forecast |

📤 Sample Request

```http
GET /forecast?days=5&start_date=today
```

📤 Response (JSON)

```json
{
  "forecast": [
    {"date": "2026-03-17", "predicted": 160.93, "lower_bound": 26.15, "upper_bound": 292.72},
    {"date": "2026-03-18", "predicted": 147.29, "lower_bound": 23.74, "upper_bound": 279.87},
    {"date": "2026-03-19", "predicted": 152.17, "lower_bound": 28.60, "upper_bound": 289.69}
  ],
  "peak_day": {
    "date": "2026-03-22",
    "value": 164.36,
    "message": "⚡ Attention! 2026-03-22 is expected to have the highest electricity consumption of the forecasted period (164.36 units). Consider shifting heavy usage to other days or using renewable sources."
  },
  "recommendations": [
    "💡 Use solar/renewable energy during peak hours to reduce grid load.",
    "💡 Consider battery storage to shift energy use to off-peak hours.",
    "💡 Schedule high-energy industrial processes during off-peak periods.",
    "💡 Encourage smart home energy management apps to reduce peak consumption."
  ]
}
```

🧠 Notes

* Use GET method only (POST not required)
* Query parameters are optional; defaults will be used if not provided
* Dates can be dynamic (today) or fixed

👨‍💻 Tech Stack

* FastAPI (Backend API)
* Prophet (Time Series Forecasting)
* Pandas & NumPy (Data Processing)

✅ Status
✔️ Model Integrated  ✔️ API Working  ✔️ Ready for Frontend Integration

🔗 Usage
This API can be integrated with:

* Web dashboards
* Mobile applications
* Smart city energy monitoring systems
