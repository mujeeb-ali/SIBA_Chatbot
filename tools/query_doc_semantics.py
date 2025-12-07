"""Simple query tool to search the docx-derived semantic index and return best matching sentences."""
import pickle
import numpy as np
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

OUT_DIR = Path('data')

with open(OUT_DIR / 'sukkur_doc_sentences.pkl','rb') as f:
    sentences = pickle.load(f)

with open(OUT_DIR / 'sukkur_vectorizer.pkl','rb') as f:
    vectorizer = pickle.load(f)

vectors = np.load(OUT_DIR / 'sukkur_vectors.npy')

def query(q, topk=5):
    qv = vectorizer.transform([q]).toarray()
    sims = cosine_similarity(qv, vectors)[0]
    idx = np.argsort(sims)[::-1][:topk]
    return [(sims[i], sentences[i]) for i in idx]

if __name__ == '__main__':
    tests = [
        'How can I improve my study habits?',
        'Admission deadline',
        'scholarship criteria',
        'hostel facilities',
        'how to apply in december'
    ]
    for t in tests:
        print('\nQuery:', t)
        for score, sent in query(t, topk=3):
            print(f'  {score:.3f} - {sent[:200]}')
