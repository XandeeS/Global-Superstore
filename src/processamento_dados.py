import pandas as pd
from pathlib import Path

def carregar_dados():

    caminho_csv = Path(__file__).parent.parent / "data" / "Global_Superstore2.csv"

    df = pd.read_csv(
        caminho_csv,
        encoding="latin-1"
    )

    df['Order Date'] = pd.to_datetime(
        df['Order Date'],
        dayfirst=True
    )

    df['Ship Date'] = pd.to_datetime(
        df['Ship Date'],
        dayfirst=True
    )

    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month

    return df