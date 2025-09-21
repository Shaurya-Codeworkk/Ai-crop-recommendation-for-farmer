import streamlit as st
import pandas as pd
import pickle

encoder = pickle.load(open("models/enocoder.pkl", 'rb'))
scaler = pickle.load(open("models/scaler.pkl", 'rb'))
model_gbc = pickle.load(open("models/model_gbc.pkl.pkl", 'rb'))
