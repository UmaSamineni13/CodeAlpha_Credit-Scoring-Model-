def create_features(df):
    df = df.copy()
    if 'Income' in df.columns and 'Debt' in df.columns:
        df['Debt_Income_Ratio'] = df['Debt'] / (df['Income'] + 1)
    return df
