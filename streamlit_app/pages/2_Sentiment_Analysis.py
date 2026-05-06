import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import load_sentiment_data, load_product_data

st.set_page_config(page_title="Sentiment Analysis", page_icon="😊")

st.title("😊 Customer Sentiment Analysis")
st.write("Analyze NLP sentiment derived from customer reviews using VADER.")

df_sentiment = load_sentiment_data()
df_products = load_product_data()

if df_sentiment is None:
    st.warning("Sentiment data not found. Please run the sentiment processing script.")
else:
    # Merge sentiment with product metadata
    df = df_sentiment.merge(df_products[['product_id', 'product_name', 'brand_name', 'primary_category']], on='product_id', how='left')
    
    # KPIs
    total_reviews = df['total_reviews'].sum()
    total_pos = df['total_positive'].sum()
    total_neu = df['total_neutral'].sum()
    total_neg = df['total_negative'].sum()
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Reviews Analyzed", f"{total_reviews:,.0f}")
    col2.metric("Positive Sentiment", f"{(total_pos/total_reviews)*100:.1f}%")
    col3.metric("Neutral Sentiment", f"{(total_neu/total_reviews)*100:.1f}%")
    col4.metric("Negative Sentiment", f"{(total_neg/total_reviews)*100:.1f}%")
    
    st.divider()
    
    # Overall Sentiment Distribution
    st.subheader("Overall Sentiment Distribution")
    fig = px.pie(
        names=['Positive', 'Neutral', 'Negative'],
        values=[total_pos, total_neu, total_neg],
        color_discrete_sequence=['#2ecc71', '#95a5a6', '#e74c3c'],
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Sentiment vs Rating Scatter
    st.subheader("Sentiment Score vs Product Rating")
    fig2 = px.scatter(
        df, x='mean_rating', y='mean_compound',
        color='primary_category', hover_name='product_name',
        labels={'mean_rating': 'Average Rating', 'mean_compound': 'Average Sentiment Score'},
        title='Correlation between Star Ratings and NLP Sentiment'
    )
    st.plotly_chart(fig2, use_container_width=True)
    
    st.divider()
    
    # Top Brands by Sentiment
    st.subheader("Brand Sentiment Leaders")
    brand_sent = df.groupby('brand_name').agg({'mean_compound': 'mean', 'total_reviews': 'sum'}).reset_index()
    brand_sent = brand_sent[brand_sent['total_reviews'] > 100].sort_values('mean_compound', ascending=False).head(10)
    fig3 = px.bar(
        brand_sent, x='mean_compound', y='brand_name', orientation='h',
        title='Top 10 Brands by Average Sentiment Score (min 100 reviews)',
        labels={'mean_compound': 'Sentiment Score', 'brand_name': 'Brand'},
        color='mean_compound', color_continuous_scale='Greens'
    )
    fig3.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig3, use_container_width=True)
