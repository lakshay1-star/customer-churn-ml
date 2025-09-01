import pandas as pd
from pathlib import Path
from typing import Tuple

# Define base paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

def load_data(path: Path = DATA_DIR / "customers.csv") -> pd.DataFrame:
    """
    Loads the customer churn data from the specified path.

    Args:
        path (Path): The file path to the CSV data.

    Returns:
        A pandas DataFrame containing the loaded data.
    """
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: The file at {path} was not found.")

def preprocess_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Preprocesses the raw customer data for modeling.

    This function handles missing values, encodes categorical features,
    and separates the features from the target variable.

    Args:
        df (pd.DataFrame): The raw customer DataFrame.

    Returns:
        A tuple containing the feature matrix (X) and the target vector (y).
    """
    # Drop customer ID as it's not a feature
    df = df.drop("CustomerID", axis=1)

    # Simple imputation: fill missing TotalCharges with the median
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)

    # One-hot encode categorical variables
    categorical_cols = df.select_dtypes(include=['object']).columns
    df_processed = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    
    # Separate features and target
    X = df_processed.drop("Churn", axis=1)
    y = df_processed["Churn"]
    
    return X, y