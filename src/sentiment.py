import pandas as pd
import numpy as np
import glob
import os
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from tqdm import tqdm

def process_sentiments(input_pattern, output_path):
    print(f"Finding files matching {input_pattern}")
    files = glob.glob(input_pattern)
    analyzer = SentimentIntensityAnalyzer()
    
    agg_stats = []
    
    for file in files:
        print(f"Processing {file}...")
        # Read file
        df = pd.read_csv(file, usecols=['product_id', 'review_text', 'rating', 'is_recommended'])
        df = df.dropna(subset=['review_text', 'product_id'])
        
        # We will compute sentiment on a sample if it's too huge, but let's do all
        # To speed up, we will just apply vader to review_text
        # But applying VADER to 1M rows takes a bit of time.
        # Let's vectorize or apply with progress
        
        def get_sentiment(text):
            if not isinstance(text, str): return 0
            # Truncate text for speed if needed
            return analyzer.polarity_scores(text[:500])['compound']
            
        tqdm.pandas(desc="VADER")
        df['compound_score'] = df['review_text'].progress_apply(get_sentiment)
        
        df['sentiment_category'] = pd.cut(
            df['compound_score'],
            bins=[-1, -0.05, 0.05, 1],
            labels=['negative', 'neutral', 'positive']
        )
        
        # Aggregate for this file
        agg = df.groupby('product_id').agg(
            mean_compound=('compound_score', 'mean'),
            review_count=('compound_score', 'count'),
            positive_count=('sentiment_category', lambda x: (x == 'positive').sum()),
            neutral_count=('sentiment_category', lambda x: (x == 'neutral').sum()),
            negative_count=('sentiment_category', lambda x: (x == 'negative').sum()),
            mean_rating=('rating', 'mean')
        ).reset_index()
        
        agg_stats.append(agg)
        
    print("Combining aggregated stats...")
    final_agg = pd.concat(agg_stats, ignore_index=True)
    
    # Re-aggregate across files
    def weighted_mean(x):
        return np.average(x, weights=final_agg.loc[x.index, 'review_count'])
        
    final_summary = final_agg.groupby('product_id').agg(
        total_reviews=('review_count', 'sum'),
        total_positive=('positive_count', 'sum'),
        total_neutral=('neutral_count', 'sum'),
        total_negative=('negative_count', 'sum')
    )
    
    # Compute overall mean compound and rating
    final_summary['mean_compound'] = (final_agg['mean_compound'] * final_agg['review_count']).groupby(final_agg['product_id']).sum() / final_summary['total_reviews']
    final_summary['mean_rating'] = (final_agg['mean_rating'] * final_agg['review_count']).groupby(final_agg['product_id']).sum() / final_summary['total_reviews']
    
    final_summary = final_summary.reset_index()
    
    final_summary.to_csv(output_path, index=False)
    print(f"Saved aggregated sentiments to {output_path}")

if __name__ == "__main__":
    os.makedirs('Data/processed', exist_ok=True)
    process_sentiments('Data/raw/reviews_*.csv', 'Data/processed/product_sentiments.csv')
