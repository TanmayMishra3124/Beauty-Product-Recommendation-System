import pandas as pd
import numpy as np
import os
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def clean_products(input_path, output_path):
    print(f"Loading products from {input_path}...")
    df = pd.read_csv(input_path)
    
    print("Initial shape:", df.shape)
    
    # Drop duplicates
    df = df.drop_duplicates(subset=['product_id'])
    
    # Handle missing values in important columns
    text_cols = ['product_name', 'brand_name', 'ingredients', 'highlights', 
                 'primary_category', 'secondary_category', 'tertiary_category']
    
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna('')
            # Clean text specifically for ingredients and highlights to remove weird formatting
            if col in ['ingredients', 'highlights']:
                df[col] = df[col].apply(clean_text)
    
    # Fill numeric NAs
    if 'rating' in df.columns:
        df['rating'] = df['rating'].fillna(0)
    if 'reviews' in df.columns:
        df['reviews'] = df['reviews'].fillna(0)
    if 'loves_count' in df.columns:
        df['loves_count'] = df['loves_count'].fillna(0)
    if 'price_usd' in df.columns:
        df['price_usd'] = df['price_usd'].fillna(df['price_usd'].median())
        
    print("Cleaned shape:", df.shape)
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned products to {output_path}")

if __name__ == "__main__":
    os.makedirs('Data/processed', exist_ok=True)
    clean_products('Data/raw/product_info.csv', 'Data/processed/cleaned_products.csv')
