"""Extract text from Undergraduate Programs PDF and prepare it for the chatbot."""
import pdfplumber
from pathlib import Path
import pickle
import json
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


def extract_pdf_text(pdf_path):
    """Extract text from PDF file using pdfplumber."""
    print(f"📄 Reading PDF: {pdf_path}")
    
    text_content = []
    all_text = []
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"   Total pages: {len(pdf.pages)}")
        
        for page_num, page in enumerate(pdf.pages, 1):
            text = page.extract_text()
            if text and text.strip():
                all_text.append(text)
                text_content.append(f"[Page {page_num}]\n{text}")
                print(f"   ✓ Extracted page {page_num} ({len(text)} chars)")
                
            # Also extract tables if present
            tables = page.extract_tables()
            if tables:
                for table_idx, table in enumerate(tables):
                    table_text = "\n".join([" | ".join(str(cell) if cell else "" for cell in row) for row in table])
                    if table_text.strip():
                        all_text.append(table_text)
                        text_content.append(f"[Page {page_num} - Table {table_idx+1}]\n{table_text}")
                        print(f"   ✓ Extracted table {table_idx+1} from page {page_num}")
    
    full_text = "\n\n".join(all_text)
    return full_text, text_content


def split_into_sentences(text):
    """Split text into meaningful chunks (by lines and sentences)."""
    lines = []
    for line in text.split('\n'):
        line = line.strip()
        if line and len(line) > 15:  # Skip very short lines
            lines.append(line)
    
    return lines


def create_semantic_index(sentences):
    """Create TF-IDF semantic index."""
    print(f"\n🔍 Creating semantic index from {len(sentences)} text chunks...")
    
    if len(sentences) == 0:
        raise ValueError("No sentences to index!")
    
    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        max_features=1000,
        ngram_range=(1, 3),
        min_df=1,
        max_df=0.9
    )
    
    # Fit and transform
    vectors = vectorizer.fit_transform(sentences)
    
    # Get top keywords
    feature_names = vectorizer.get_feature_names_out()
    tfidf_scores = vectors.sum(axis=0).A1
    top_indices = tfidf_scores.argsort()[-100:][::-1]
    top_keywords = [feature_names[i] for i in top_indices]
    
    print(f"   ✓ Created {vectors.shape[0]} vectors with {vectors.shape[1]} features")
    print(f"   ✓ Top keywords: {', '.join(top_keywords[:30])}")
    
    return vectorizer, vectors, top_keywords


def save_undergraduate_data(sentences, vectorizer, vectors, keywords, output_dir):
    """Save processed undergraduate programs data."""
    output_dir = Path(output_dir)
    
    # Save sentences
    sentences_file = output_dir / 'undergraduate_programs_sentences.pkl'
    with open(sentences_file, 'wb') as f:
        pickle.dump(sentences, f)
    print(f"\n💾 Saved {len(sentences)} sentences to: {sentences_file}")
    
    # Save vectorizer
    vectorizer_file = output_dir / 'undergraduate_programs_vectorizer.pkl'
    with open(vectorizer_file, 'wb') as f:
        pickle.dump(vectorizer, f)
    print(f"💾 Saved vectorizer to: {vectorizer_file}")
    
    # Save vectors
    vectors_file = output_dir / 'undergraduate_programs_vectors.npy'
    np.save(vectors_file, vectors.toarray())
    print(f"💾 Saved vectors to: {vectors_file}")
    
    # Save keywords
    keywords_file = output_dir / 'undergraduate_programs_keywords.json'
    with open(keywords_file, 'w', encoding='utf-8') as f:
        json.dump(keywords, f, indent=2)
    print(f"💾 Saved keywords to: {keywords_file}")
    
    # Save full text
    text_file = output_dir / 'Undergraduate_Programs.txt'
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sentences))
    print(f"💾 Saved full text to: {text_file}")


def main():
    pdf_path = Path('Undergraduate Programs.pdf')
    
    if not pdf_path.exists():
        print(f"❌ ERROR: {pdf_path} not found!")
        return
    
    print("="*80)
    print("📚 Extracting Undergraduate Programs PDF for Chatbot")
    print("="*80)
    
    # Extract text
    full_text, pages = extract_pdf_text(pdf_path)
    
    print(f"\n📏 Total characters extracted: {len(full_text)}")
    
    if len(full_text) == 0:
        print("\n⚠️  WARNING: No text extracted from PDF!")
        print("   This PDF might be image-based or corrupted.")
        return
    
    # Split into chunks
    sentences = split_into_sentences(full_text)
    print(f"\n📊 Extracted {len(sentences)} text chunks")
    
    if len(sentences) == 0:
        print("\n⚠️  WARNING: No valid text chunks after processing!")
        return
    
    # Show sample
    print("\n📄 Sample extracted text:")
    for i, sent in enumerate(sentences[:5]):
        preview = sent[:120] + "..." if len(sent) > 120 else sent
        print(f"   {i+1}. {preview}")
    
    # Create semantic index
    vectorizer, vectors, keywords = create_semantic_index(sentences)
    
    # Save everything
    save_undergraduate_data(sentences, vectorizer, vectors, keywords, output_dir='data')
    
    print("\n" + "="*80)
    print("✅ SUCCESS! Undergraduate programs data is ready for the chatbot")
    print("="*80)
    print("\n🔧 Next steps:")
    print("   1. Update chatbot to load this data")
    print("   2. Test with program-related questions like:")
    print("      - 'What undergraduate programs are offered?'")
    print("      - 'Tell me about the CS program'")
    print("      - 'What is the duration of BBA program?'")


if __name__ == '__main__':
    main()
