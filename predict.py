# predict.py
from prophet import Prophet
import joblib
import pandas as pd

def predict_future(days=7, model_path="energy_model.pkl", start_date="2026-03-18"):
    """
    Predict future energy demand and return structured JSON-ready output
    :param days: Number of future days to forecast
    :param model_path: Path to trained Prophet model
    :param start_date: "today" for dynamic start or fixed date "YYYY-MM-DD"
    :return: dict containing forecast list, peak day info, recommendations
    """
    # Load trained model
    model = joblib.load(model_path)

    # Determine start date
    if start_date.lower() == "today":
        start_dt = pd.Timestamp.now().normalize()  # today at 00:00
    else:
        start_dt = pd.to_datetime(start_date)

    # Create future dates
    future_dates = pd.DataFrame({'ds': pd.date_range(start=start_dt, periods=days, freq='D')})
    forecast = model.predict(future_dates)

    # Format future forecast
    future_forecast = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].copy()
    future_forecast['ds'] = future_forecast['ds'].dt.strftime('%Y-%m-%d')  # convert to string
    future_forecast = future_forecast.round(2)

    # Determine peak day
    peak_row = future_forecast.loc[future_forecast['yhat'].idxmax()]
    peak_day = peak_row['ds']
    peak_value = peak_row['yhat']

    # User-friendly peak day message
    peak_day_info = {
        "date": peak_day,
        "value": round(peak_value, 2),
        "message": (
            f"⚡ Attention! {peak_day} is expected to have the highest electricity consumption "
            f"of the forecasted period ({round(peak_value, 2)} units). "
            "Consider shifting heavy usage to other days or using renewable sources."
        )
    }

    # Creative / hackathon-worthy recommendations
    recommendations = []
    if peak_value > future_forecast['yhat'].mean():
        recommendations.extend([
            "💡 Use solar/renewable energy during peak hours to reduce grid load.",
            "💡 Consider battery storage to shift energy use to off-peak hours.",
            "💡 Schedule high-energy industrial processes during off-peak periods.",
            "💡 Encourage smart home energy management apps to reduce peak consumption.",
            "💡 Aggregate neighborhood rooftop solar to feed grid during peak hours.",
            "💡 Notify high-consumption users to adjust usage on peak days."
        ])
    else:
        recommendations.extend([
            "💡 Energy consumption is normal; maintain usual renewable usage.",
            "💡 Encourage community energy savings to further reduce peak load.",
            "💡 Use smart scheduling for EV charging or heavy appliances.",
            "💡 Monitor and optimize HVAC systems to maintain efficiency."
        ])

    # Convert forecast DataFrame to list of dicts
    forecast_list = future_forecast.rename(columns={
        'ds': 'date',
        'yhat': 'predicted',
        'yhat_lower': 'lower_bound',
        'yhat_upper': 'upper_bound'
    }).to_dict(orient='records')

    return {
        "forecast": forecast_list,
        "peak_day": peak_day_info,
        "recommendations": recommendations
    }

# Standalone test/demo
if __name__ == "__main__":
    print("\n===== Energy Demand Forecast =====\n")
    days = int(input("Enter number of future days to forecast: "))
    start_option = input("Enter start date (YYYY-MM-DD) or 'today' for dynamic forecast [default 18-03-2026]: ")
    if not start_option:
        start_option = "2026-03-18"

    result = predict_future(days=days, start_date=start_option)

    print("\n📅 Forecast Table:")
    for row in result['forecast']:
        print(f"{row['date']}: Predicted={row['predicted']}, Lower={row['lower_bound']}, Upper={row['upper_bound']}")

    print("\n🔹 Peak Day:")
    print(result['peak_day']['message'])

    print("\n🔹 Recommendations:")
    for rec in result['recommendations']:
        print(rec)

    print("\n================================\n")