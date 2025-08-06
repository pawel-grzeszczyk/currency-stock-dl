import pandas as pd

def select_and_dtypes(df: pd.DataFrame):

    df = df[['Date', 'Price']].copy()
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    df['Price'] = df['Price'].astype(str).str.replace(',', '').astype(float)

    df.columns = [col.lower() for col in df.columns]
    return df