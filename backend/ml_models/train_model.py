import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from predictive_model import create_lstm_model
import tensorflow as tf

def train_model(data_path, save_path):
    """
    Train LSTM model on historical crypto price data.
    """
    # Load and preprocess data
    df = pd.read_csv(data_path)
    data = df['close'].values.reshape(-1, 1)

    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)

    train_size = int(len(data) * 0.8)
    train_data = scaled_data[:train_size]
    test_data = scaled_data[train_size:]

    X_train, y_train = [], []
    for i in range(60, len(train_data)):
        X_train.append(train_data[i-60:i, 0])
        X_train = np.reshape(X_train, (X_train.shape[0], X_train.shape[1], 1))

        # Train model
        model = create_lstm_model((X_train.shape[1], 1))
        model.fit(X_train, y_train, batch_size=32, epochs=50)

        # Save model
        model.save(save_path)