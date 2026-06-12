import pandas as pd


def preprocess_data(df):
    df = df.copy()
    df = df.dropna()
    return df
