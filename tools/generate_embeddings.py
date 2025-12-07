"""Optional: Generate embeddings for FAQ dataset using sentence-transformers.

This is optional but recommended for better semantic search.
Install: pip install sentence-transformers

Usage:
    python tools/generate_embeddings.py

Outputs:
- data/faq_embeddings.npy (dense vectors)
- data/faq_texts.pkl (questions for reference)
"""
import sys
import pickle
import numpy as np
from pathlib import Path

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("ERROR: sentence-transformers not installed")
    print("Install with: pip install sentence-transformers")
    sys.exit(1)

import pandas as pd

DATA_DIR = Path('data')
FAQ_CSV = DATA_DIR / 'Chatbot_Dataset_bilingual.csv'

def main():
    if not FAQ_CSV.exists():
        print(f"ERROR: {FAQ_CSV} not found")
        return
    
    print("Loading FAQ dataset...")
    df = pd.read_csv(FAQ_CSV)
    questions = df['question'].tolist()
    print(f"Found {len(questions)} questions")
    
    print("Loading sentence-transformer model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Generating embeddings...")
    embeddings = model.encode(questions, show_progress_bar=True, convert_to_numpy=True)
    
    # Save
    np.save(DATA_DIR / 'faq_embeddings.npy', embeddings)
    with open(DATA_DIR / 'faq_texts.pkl', 'wb') as f:
        pickle.dump(questions, f)
    
    print(f"Saved embeddings: {DATA_DIR / 'faq_embeddings.npy'}")
    print(f"Shape: {embeddings.shape}")
    print("Done.")

if __name__ == '__main__':
    main()
