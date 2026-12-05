"""Optional TensorFlow time-series baseline; install tensorflow separately."""
import tensorflow as tf
from tensorflow.keras import layers, Sequential
def build_model(window=24,features=5):
    model=Sequential([layers.Input((window,features)),layers.LSTM(48),layers.Dropout(.2),layers.Dense(24,activation='relu'),layers.Dense(1)])
    model.compile(optimizer='adam',loss='mse',metrics=['mae']); return model
