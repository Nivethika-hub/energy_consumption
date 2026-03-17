# preprocess.py
import pandas as pd

def load_and_preprocess(file_path="D:\\energy_module\\data.csv\\train.csv"):
    """
    Load train.csv and preprocess it for Prophet.
    Keeps only datetime and electricity_consumption columns.
    """
    df = pd.read_csv(file_path)

    # Keep only necessary columns
    df = df[['datetime', 'electricity_consumption']]

    # Ensure datetime format
    df['datetime'] = pd.to_datetime(df['datetime'])

    # Rename columns for Prophet
    df = df.rename(columns={'datetime': 'ds', 'electricity_consumption': 'y'})

    # Sort by date
    df = df.sort_values('ds')

    # Handle missing values (forward fill)
    df['y'] = df['y'].ffill()

    return df

if __name__ == "__main__":
    df = load_and_preprocess()
    print("Preprocessed DataFrame head:")
    print(df.head())
    print("\nDataFrame info:")
    print(df.info())