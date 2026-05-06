import pandas as pd
import os

def engineer_features(input_path, output_path):
    print(f"Loading cleaned products from {input_path}...")
    df = pd.read_csv(input_path)
    
    # Fill NAs in text columns just in case
    text_cols = ['brand_name', 'primary_category', 'secondary_category', 'ingredients', 'highlights']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna('')
            
    # Create combined_features
    # Giving more weight to brand and category by repeating them might be an option, but let's stick to simple concatenation
    df['combined_features'] = (
        df['brand_name'] + " " +
        df['primary_category'] + " " +
        df['secondary_category'] + " " +
        df['ingredients'] + " " +
        df['highlights']
    )
    
    # Clean up double spaces
    df['combined_features'] = df['combined_features'].apply(lambda x: ' '.join(x.split()))
    
    print("Features engineered. Shape:", df.shape)
    df.to_csv(output_path, index=False)
    print(f"Saved featured products to {output_path}")

if __name__ == "__main__":
    os.makedirs('Data/processed', exist_ok=True)
    engineer_features('Data/processed/cleaned_products.csv', 'Data/processed/featured_products.csv')
