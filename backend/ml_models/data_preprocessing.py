import pandas as pd

def clean_data(data_path, save_path):
    """
    Clean and preprocess raw data for ML training. 
    """
    df = pd.read_csv(data_path)
    df = df.dropna() # Drop rows with missing values
    df = df[df['volume'] > 0] # Remove rows with no volume
    df.to_csv(save_path, index=False)