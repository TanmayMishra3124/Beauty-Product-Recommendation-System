# Beauty Product Recommendation System

An end-to-end Machine Learning and NLP project that recommends beauty and skincare products based on Sephora datasets. It features a content-based recommendation engine, sentiment analysis on customer reviews, and a professional, interactive Streamlit dashboard.

## 📸 Screenshots

### 1. Customer Sentiment Analysis
![Customer Sentiment](screenshots/customer_sentiment.png)

### 2. Top Rated Products
![Top Rated Products](screenshots/top_rated_product.png)

### 3. Trending Categories
![Trending Categories](screenshots/Trending%20category.png)

### 4. Business Insights
![Business Insights](screenshots/Buisness_insight.png)

## 🎯 Overview
This project uses the **Sephora Beauty Products & Skincare Reviews dataset** to generate personalized product recommendations. It bridges the gap between raw e-commerce data and actionable business intelligence by leveraging ML and text analytics.

## ⚙️ Architecture & Tech Stack
- **Languages**: Python (Pandas, NumPy)
- **Machine Learning**: Scikit-learn (TF-IDF, Cosine Similarity)
- **NLP**: NLTK, VADER Sentiment, TextBlob
- **Dashboard UI**: Streamlit, Plotly
- **Data Storage**: Local CSV processing and pickled model objects

## 🔄 Recommendation Workflow
1. **Data Preprocessing**: Fill missing values and clean HTML/formatting from ingredient lists and descriptions.
2. **Feature Engineering**: Concatenate `brand_name`, `primary_category`, `ingredients`, and `highlights` into a single `combined_features` column.
3. **Vectorization**: Fit a `TfidfVectorizer` to convert the text metadata into numerical matrices.
4. **Similarity Calculation**: When a user selects a product, calculate its `Cosine Similarity` against all other products in the dataset.
5. **Output**: Return the Top 5 most similar products, displaying their brand, rating, and ingredients.

## 🚀 Setup Instructions
1. Clone the repository.
2. Create a virtual environment: `python3 -m venv venv`
3. Activate the environment: 
   - Mac/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. Install requirements: `pip install -r requirements.txt`
5. Place the dataset files into `Data/raw/`.
6. Run the preprocessing scripts:
   - `python src/preprocessing.py`
   - `python src/feature_engineering.py`
   - `python src/sentiment.py`
   - `python src/recommender.py`
7. Launch the Streamlit app: 
   ```bash
   streamlit run streamlit_app/app.py
   ```

## 💡 Business Insights
- **Sentiment Nuance**: High star ratings don't always mean perfect sentiment. NLP reveals mixed feedback even on 4.5+ star products (e.g. complaints about pricing on luxury brands).
- **Ingredient Focus**: Skincare products heavily marketing "clean" active ingredients (Vitamin C, Niacinamide) observe significantly higher customer engagement (`loves_count`).
- **Category Saturation**: The "Moisturizers" and "Serums" categories have the highest competition but also drive the highest volume of platform reviews.

## 🔮 Future Improvements
- **Collaborative Filtering**: Incorporate user-item interaction matrices (using algorithms like SVD or LightFM) to recommend products based on "users who liked this also liked".
- **Deep Learning NLP**: Upgrade from VADER to a transformer model (like HuggingFace `DistilBERT`) for more nuanced contextual sentiment extraction.
- **Dynamic Data Ingestion**: Set up an ETL pipeline to ingest new product reviews periodically from a live database instead of static CSVs.
