import streamlit as st
import plotly.express as px
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import load_product_data

st.set_page_config(page_title="Trending Categories", page_icon="📈")

st.title("📈 Trending Categories & Brands")
st.write("Visualizations of popular categories, brand dominance, and ratings.")

df = load_product_data()

st.subheader("Category Popularity (By Total Products)")
cat_counts = df['primary_category'].value_counts().reset_index()
cat_counts.columns = ['primary_category', 'count']
fig1 = px.bar(
    cat_counts.head(15), x='count', y='primary_category', orientation='h',
    title='Top 15 Primary Product Categories',
    color='count', color_continuous_scale='Purples'
)
fig1.update_layout(yaxis={'categoryorder': 'total ascending'})
st.plotly_chart(fig1, use_container_width=True)

st.divider()

st.subheader("Brand Popularity Treemap")
brand_cat = df.groupby(['brand_name', 'primary_category']).size().reset_index(name='count')
brand_totals = brand_cat.groupby('brand_name')['count'].sum().reset_index()
top_brands = brand_totals.sort_values('count', ascending=False).head(30)['brand_name']
brand_cat_filtered = brand_cat[brand_cat['brand_name'].isin(top_brands)]

fig2 = px.treemap(
    brand_cat_filtered, path=[px.Constant("All Brands"), 'brand_name', 'primary_category'], values='count',
    title='Top 30 Brands and their Product Categories',
    color='count', color_continuous_scale='Blues'
)
fig2.update_traces(root_color="lightgrey")
st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("Category-Rating Heatmap")
cat_rating = df.groupby('primary_category').agg({'rating': 'mean', 'product_id': 'count'}).reset_index()
cat_rating = cat_rating[cat_rating['product_id'] > 20] # Filter categories with enough products
fig3 = px.density_heatmap(
    df[df['primary_category'].isin(cat_rating['primary_category'].head(20))],
    x="rating", y="primary_category",
    title="Heatmap of Ratings across Top Categories",
    color_continuous_scale="Viridis"
)
st.plotly_chart(fig3, use_container_width=True)
