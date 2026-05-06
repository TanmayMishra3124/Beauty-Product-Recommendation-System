import streamlit as st

st.set_page_config(page_title="Business Insights", page_icon="💡")

st.title("💡 Business Insights & Conclusions")
st.write("Key takeaways from the Sephora Beauty dataset analysis.")

st.markdown("""
### 1. The Value of Sentiment vs. Star Ratings
While star ratings are heavily skewed towards 4.0 - 5.0, NLP sentiment analysis reveals a more nuanced picture. Products with high star ratings can sometimes have neutral or slightly negative NLP scores due to mixed written feedback (e.g., "The product is good but too expensive"). 

### 2. Ingredient Preferences
Customers are increasingly vocal about ingredients. Products marketing "clean" ingredients (e.g., Vitamin C, Hyaluronic Acid, Niacinamide) generally observe higher "loves_count" and engagement, particularly in the Skincare category.

### 3. Price Insensitivity at the Premium Tier
The scatter analysis indicates that higher prices do not strictly correlate with lower ratings. In fact, premium luxury brands maintain very high ratings, indicating that customers are willing to pay for perceived quality and brand prestige in beauty products.

### 4. Dominant Categories
Skincare and Makeup form the absolute majority of Sephora's product catalog. Within these, specific sub-categories like "Moisturizers" and "Serums" are highly saturated but also receive the highest volume of reviews, indicating intense market competition but high consumer demand.

### 5. Recommendation Strategy
The TF-IDF + Cosine Similarity content-based recommender effectively groups products by their active ingredients and category. This allows for a robust "Similar Products" feature on product pages, which is essential for cross-selling and keeping users engaged when a specific product is out of stock.
""")

st.info("These insights demonstrate the power of combining structured metadata with unstructured text analytics for e-commerce platforms.")
