import streamlit as st
import plotly.express as px
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import load_product_data

st.set_page_config(page_title="Top Rated Products", page_icon="⭐")

st.title("⭐ Top Rated Beauty Products")
st.write("Explore the best products Sephora has to offer based on customer ratings and popularity.")

df = load_product_data()

# Filters
col1, col2 = st.columns(2)
with col1:
    categories = ['All'] + sorted([c for c in df['primary_category'].dropna().unique() if c])
    selected_category = st.selectbox("Select Category", categories)
with col2:
    min_reviews = st.number_input("Minimum Reviews", min_value=0, value=50, step=10)

filtered_df = df[df['reviews'] >= min_reviews]
if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['primary_category'] == selected_category]

# Sort by rating and loves
top_products = filtered_df.sort_values(by=['rating', 'loves_count'], ascending=[False, False]).head(20)

st.subheader(f"Top 20 Products {'in ' + selected_category if selected_category != 'All' else ''}")
st.dataframe(
    top_products[['product_name', 'brand_name', 'rating', 'reviews', 'loves_count', 'price_usd']],
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("Price vs. Rating Analysis")
fig = px.scatter(
    filtered_df, x='price_usd', y='rating', size='reviews', color='brand_name',
    hover_name='product_name', log_x=True,
    title='Price Distribution against Ratings (Size represents review count)',
    labels={'price_usd': 'Price (USD) - Log Scale', 'rating': 'Star Rating'}
)
st.plotly_chart(fig, use_container_width=True)
