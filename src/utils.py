import pandas as pd
import joblib
import streamlit as st
import os

@st.cache_data
def load_product_data():
    return pd.read_csv('Data/processed/featured_products.csv')

@st.cache_data
def load_sentiment_data():
    # If the file exists, load it, otherwise return None
    path = 'Data/processed/product_sentiments.csv'
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

@st.cache_resource
def load_models():
    tfidf_vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
    tfidf_matrix = joblib.load('models/tfidf_matrix.pkl')
    return tfidf_vectorizer, tfidf_matrix
