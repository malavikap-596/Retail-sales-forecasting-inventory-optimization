import pandas as pd

def preprocess_data(df):
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
    
    df = df.dropna(subset=['Date'])
    df = df.sort_values('Date')

    df = df.ffill()
    df = df[df['Weekly_Sales'] > 0]

    return df