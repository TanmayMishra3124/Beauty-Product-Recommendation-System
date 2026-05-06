import streamlit as st
import os
import sys

# Add the parent directory to sys.path to allow importing from src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(
    page_title="Beauty Recommender & Analytics",
    page_icon="💄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply a clean light theme using markdown (if not configured in .streamlit/config.toml)
st.markdown("""
    <style>
        .reportview-container {
            background: #ffffff;
        }
        .sidebar .sidebar-content {
            background: #f8f9fa;
        }
        h1, h2, h3 {
            color: #2c3e50;
        }
    </style>
""", unsafe_allow_html=True)

st.title("💄 Beauty Product Recommendation & Analytics Dashboard")
st.write("""
Welcome to the Beauty Product Recommendation System! This dashboard is built on the Sephora dataset (8,000+ products and 1 million+ reviews).
Navigate through the sidebar to explore:
- **Product Recommender**: Find similar products based on ingredients, category, and brand.
- **Sentiment Analysis**: Understand customer sentiment based on VADER NLP analysis.
- **Top Rated Products**: Discover the highest rated products.
- **Trending Categories**: Explore category popularity and rating heatmaps.
- **Business Insights**: Deep dive into key e-commerce findings.
""")
