import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def create_lstm_model(input_share):
    """
    Create and compile as LSTM model for price prediction.
    """
    model = Sequential([
        LSTM(50, return_sequences=True, input_shape=input_shape), 
        LSTM(50, return_sequences=False),
        Dense(25, activation='relu'),
        Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse')
    return model