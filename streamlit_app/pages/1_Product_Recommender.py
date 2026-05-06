import streamlit as st
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import load_product_data, load_models
from src.recommender import get_recommendations

st.set_page_config(page_title="Product Recommender", page_icon="✨")

st.title("✨ Beauty Product Recommender")
st.write("Find similar skincare and beauty products based on ingredients, brand, and category.")

# Load Data and Models
df_products = load_product_data()
tfidf_vectorizer, tfidf_matrix = load_models()

# Search Bar
product_list = df_products['product_name'].tolist()
selected_product = st.selectbox("Search for a Product", [""] + product_list)

if selected_product:
    st.subheader(f"Top Recommendations for: {selected_product}")
    
    with st.spinner("Finding similar products..."):
        recommendations = get_recommendations(selected_product, df_products, tfidf_matrix, top_n=5)
        
    if recommendations is not None and not recommendations.empty:
        for idx, row in recommendations.iterrows():
            with st.container():
                st.markdown(f"### {row['product_name']}")
                st.markdown(f"**Brand**: {row['brand_name']} | **Category**: {row['primary_category']}")
                st.markdown(f"**Rating**: ⭐ {row['rating']} ({int(row['reviews'])} reviews) | **Price**: ${row['price_usd']}")
                with st.expander("Ingredients & Highlights"):
                    st.write(row['ingredients'])
                    st.write(row['highlights'])
                st.divider()
    else:
        st.warning("Could not find recommendations for this product.")
