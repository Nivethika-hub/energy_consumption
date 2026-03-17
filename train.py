# train.py
from prophet import Prophet
import joblib
from preprocess import load_and_preprocess

def train_model(file_path="D:\\energy_module\\data.csv\\train.csv", model_path="energy_model.pkl"):
    """
    Train a Prophet model on the dataset and save it.
    """
    # Load and preprocess the data
    df = load_and_preprocess(file_path)
    print("Data loaded for training:")
    print(df.head())

    # Initialize Prophet
    model = Prophet(yearly_seasonality=True, daily_seasonality=False)

    # Train the model
    print("Training the model...")
    model.fit(df)
    print("Model training completed!")

    # Save the trained model
    joblib.dump(model, model_path)
    print(f"Trained model saved to {model_path}")

if __name__ == "__main__":
    train_model()