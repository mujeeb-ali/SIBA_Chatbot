"""Optional: Generate embeddings for the docx-extracted sentences.

Install: pip install sentence-transformers

Usage:
    python tools/generate_doc_embeddings.py

Outputs:
- data/doc_embeddings.npy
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

DATA_DIR = Path('data')
SENTENCES_PKL = DATA_DIR / 'sukkur_doc_sentences.pkl'

def main():
    if not SENTENCES_PKL.exists():
        print(f"ERROR: {SENTENCES_PKL} not found")
        print("Run tools/extract_docx_semantic_index.py first")
        return
    
    with open(SENTENCES_PKL, 'rb') as f:
        sentences = pickle.load(f)
    
    print(f"Loaded {len(sentences)} sentences from document")
    
    print("Loading sentence-transformer model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Generating embeddings...")
    embeddings = model.encode(sentences, show_progress_bar=True, convert_to_numpy=True)
    
    # Save
    np.save(DATA_DIR / 'doc_embeddings.npy', embeddings)
    print(f"Saved: {DATA_DIR / 'doc_embeddings.npy'}")
    print(f"Shape: {embeddings.shape}")
    print("Done.")

if __name__ == '__main__':
    main()
