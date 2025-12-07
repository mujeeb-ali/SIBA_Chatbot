"""Extract text from a .docx file and create a semantic index (TF-IDF vectors).

Saves:
- data/Sukkur_IBA_University_Details.txt (full extracted text)
- data/sukkur_doc_sentences.pkl (list of sentences)
- data/sukkur_vectorizer.pkl (TF-IDF vectorizer)
- data/sukkur_vectors.npy (TF-IDF matrix)
- data/sukkur_top_keywords.json (top keywords)

This uses only standard library plus sklearn/numpy which are expected in the project.
No API key needed for this extraction step.
"""
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import re
import pickle
import json

from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

DOCX_PATH = Path("Sukkur IBA University Details.docx")
OUT_DIR = Path("data")
OUT_DIR.mkdir(exist_ok=True)

def extract_docx_text(path: Path) -> str:
    # docx is a zip archive; main document is word/document.xml
    with zipfile.ZipFile(path) as z:
        with z.open('word/document.xml') as f:
            xml = f.read()
    root = ET.fromstring(xml)
    # Namespaces in docx XML
    namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    paragraphs = []
    for para in root.findall('.//w:p', namespace):
        texts = [t.text for t in para.findall('.//w:t', namespace) if t.text]
        if texts:
            paragraphs.append(''.join(texts))
    return '\n\n'.join(paragraphs)


def split_sentences(text: str):
    # naive sentence splitter by punctuation
    # preserve paragraphs as well
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    sentences = []
    for p in paragraphs:
        # split on . ? ! but keep abbreviations naive approach
        parts = re.split(r'(?<=[\.\?\!])\s+', p)
        for s in parts:
            s = s.strip()
            if len(s) > 20:  # keep reasonably long sentences
                sentences.append(s)
    return sentences


def build_tfidf(sentences):
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2), stop_words='english')
    X = vectorizer.fit_transform(sentences)
    return vectorizer, X


def top_keywords(vectorizer, top_n=100):
    # Use idf to get important terms
    idf = vectorizer.idf_
    terms = vectorizer.get_feature_names_out()
    idx = np.argsort(idf)[::-1][:top_n]
    return [terms[i] for i in idx]


def main():
    if not DOCX_PATH.exists():
        print(f'Error: {DOCX_PATH} not found in workspace root')
        return
    print(f'Reading {DOCX_PATH} ...')
    text = extract_docx_text(DOCX_PATH)
    out_txt = OUT_DIR / 'Sukkur_IBA_University_Details.txt'
    out_txt.write_text(text, encoding='utf-8')
    print(f'Wrote extracted text to {out_txt}')

    sentences = split_sentences(text)
    with open(OUT_DIR / 'sukkur_doc_sentences.pkl', 'wb') as f:
        pickle.dump(sentences, f)
    print(f'Saved {len(sentences)} sentences')

    print('Building TF-IDF vectorizer...')
    vectorizer, X = build_tfidf(sentences)
    with open(OUT_DIR / 'sukkur_vectorizer.pkl', 'wb') as f:
        pickle.dump(vectorizer, f)
    np.save(OUT_DIR / 'sukkur_vectors.npy', X.toarray())
    print('Saved vectorizer and vectors')

    keywords = top_keywords(vectorizer, top_n=200)
    with open(OUT_DIR / 'sukkur_top_keywords.json', 'w', encoding='utf-8') as f:
        json.dump(keywords, f, ensure_ascii=False, indent=2)
    print(f'Saved top {len(keywords)} keywords')

    print('Done.')

if __name__ == "__main__":
    main()
