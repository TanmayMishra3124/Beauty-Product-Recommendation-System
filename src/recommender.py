import pandas as pd
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def train_recommender(input_path, model_dir):
    print(f"Loading featured products from {input_path}...")
    df = pd.read_csv(input_path)
    
    # Ensure combined_features is string
    df['combined_features'] = df['combined_features'].fillna('').astype(str)
    
    print("Fitting TF-IDF Vectorizer...")
    # Use stop_words='english' and potentially limit max_features if needed, but 8.5k docs is fine
    tfidf = TfidfVectorizer(stop_words='english', max_features=10000)
    tfidf_matrix = tfidf.fit_transform(df['combined_features'])
    
    print("TF-IDF matrix shape:", tfidf_matrix.shape)
    
    # Save the models
    os.makedirs(model_dir, exist_ok=True)
    joblib.dump(tfidf, os.path.join(model_dir, 'tfidf_vectorizer.pkl'))
    joblib.dump(tfidf_matrix, os.path.join(model_dir, 'tfidf_matrix.pkl'))
    
    print(f"Saved tfidf_vectorizer.pkl and tfidf_matrix.pkl to {model_dir}")

def get_recommendations(product_name, df, tfidf_matrix, top_n=5):
    # Find the index of the product
    idx = df[df['product_name'].str.contains(product_name, case=False, na=False)].index
    if len(idx) == 0:
        return None
    idx = idx[0]
    
    # Compute similarity only for the specific product against all others
    product_vector = tfidf_matrix[idx]
    cosine_sim = cosine_similarity(product_vector, tfidf_matrix).flatten()
    
    # Get top similar indices
    sim_scores = list(enumerate(cosine_sim))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]  # skip the product itself
    
    product_indices = [i[0] for i in sim_scores]
    return df.iloc[product_indices]

if __name__ == "__main__":
    train_recommender('Data/processed/featured_products.csv', 'models/')
