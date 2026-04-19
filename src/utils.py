import os
import pandas as pd

def create_dirs():
    """Create required folders if not exist"""
    dirs = ["outputs", "outputs/plots"]
    for d in dirs:
        os.makedirs(d, exist_ok=True)

def save_dataframe(df, path):
    """Save dataframe to CSV"""
    df.to_csv(path, index=False)

def load_data(path):
    """Load CSV file"""
    return pd.read_csv(path)