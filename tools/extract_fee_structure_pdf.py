"""Extract text from Fee Structure PDF and prepare it for the chatbot."""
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
    with pdfplumber.open(pdf_path) as pdf:
        print(f"   Total pages: {len(pdf.pages)}")
        
        for page_num, page in enumerate(pdf.pages, 1):
            text = page.extract_text()
            if text and text.strip():
                text_content.append(f"[Page {page_num}]\n{text}")
                print(f"   ✓ Extracted page {page_num} ({len(text)} chars)")
                
            # Also extract tables if present
            tables = page.extract_tables()
            if tables:
                for table_idx, table in enumerate(tables):
                    table_text = "\n".join([" | ".join(str(cell) if cell else "" for cell in row) for row in table])
                    if table_text.strip():
                        text_content.append(f"[Page {page_num} - Table {table_idx+1}]\n{table_text}")
                        print(f"   ✓ Extracted table {table_idx+1} from page {page_num}")
    
    full_text = "\n\n".join(text_content)
    return full_text, text_content


def split_into_sentences(text):
    """Split text into meaningful chunks (by lines and sentences)."""
    # Split by newlines and periods
    lines = []
    for line in text.split('\n'):
        line = line.strip()
        if line and len(line) > 10:  # Skip very short lines
            lines.append(line)
    
    return lines


def create_semantic_index(sentences):
    """Create TF-IDF semantic index for the fee structure data."""
    print(f"\n🔍 Creating semantic index from {len(sentences)} text chunks...")
    
    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        max_features=500,
        ngram_range=(1, 3),
        stop_words='english',
        min_df=1
    )
    
    # Fit and transform
    vectors = vectorizer.fit_transform(sentences)
    
    # Get top keywords
    feature_names = vectorizer.get_feature_names_out()
    tfidf_scores = vectors.sum(axis=0).A1
    top_indices = tfidf_scores.argsort()[-50:][::-1]
    top_keywords = [feature_names[i] for i in top_indices]
    
    print(f"   ✓ Created {vectors.shape[0]} vectors with {vectors.shape[1]} features")
    print(f"   ✓ Top keywords: {', '.join(top_keywords[:20])}")
    
    return vectorizer, vectors, top_keywords


def save_fee_structure_data(sentences, vectorizer, vectors, keywords, output_dir):
    """Save processed fee structure data."""
    output_dir = Path(output_dir)
    
    # Save sentences
    sentences_file = output_dir / 'fee_structure_sentences.pkl'
    with open(sentences_file, 'wb') as f:
        pickle.dump(sentences, f)
    print(f"\n💾 Saved {len(sentences)} sentences to: {sentences_file}")
    
    # Save vectorizer
    vectorizer_file = output_dir / 'fee_structure_vectorizer.pkl'
    with open(vectorizer_file, 'wb') as f:
        pickle.dump(vectorizer, f)
    print(f"💾 Saved vectorizer to: {vectorizer_file}")
    
    # Save vectors
    vectors_file = output_dir / 'fee_structure_vectors.npy'
    np.save(vectors_file, vectors.toarray())
    print(f"💾 Saved vectors to: {vectors_file}")
    
    # Save keywords
    keywords_file = output_dir / 'fee_structure_keywords.json'
    with open(keywords_file, 'w', encoding='utf-8') as f:
        json.dump(keywords, f, indent=2)
    print(f"💾 Saved keywords to: {keywords_file}")
    
    # Save full text
    text_file = output_dir / 'Fee_Structure_2025-26.txt'
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sentences))
    print(f"💾 Saved full text to: {text_file}")


def main():
    pdf_path = Path('Fee Structure Main Campus 2025-26.pdf')
    
    if not pdf_path.exists():
        print(f"❌ ERROR: {pdf_path} not found!")
        return
    
    print("="*80)
    print("📚 Extracting Fee Structure PDF for Chatbot")
    print("="*80)
    
    # Extract text
    full_text, pages = extract_pdf_text(pdf_path)
    
    # Debug: Save raw extracted text
    debug_file = Path('data/fee_structure_raw_debug.txt')
    with open(debug_file, 'w', encoding='utf-8') as f:
        f.write(full_text)
    print(f"\n📝 Saved raw text to: {debug_file}")
    print(f"📏 Total characters extracted: {len(full_text)}")
    
    # Split into chunks
    sentences = split_into_sentences(full_text)
    print(f"\n📊 Extracted {len(sentences)} text chunks")
    
    if len(sentences) == 0:
        print("\n⚠️  WARNING: No text extracted from PDF!")
        print("   This PDF might be:")
        print("   - Image-based (scanned document)")
        print("   - Password protected")
        print("   - Corrupted")
        print("\n💡 Please manually copy the fee structure text and I'll help you format it.")
        return
    
    # Show sample
    print("\n📄 Sample extracted text:")
    for i, sent in enumerate(sentences[:5]):
        print(f"   {i+1}. {sent[:100]}...")
    
    # Create semantic index
    vectorizer, vectors, keywords = create_semantic_index(sentences)
    
    # Save everything
    save_fee_structure_data(sentences, vectorizer, vectors, keywords, output_dir='data')
    
    print("\n" + "="*80)
    print("✅ SUCCESS! Fee structure data is ready for the chatbot")
    print("="*80)
    print("\n🔧 Next steps:")
    print("   1. The chatbot will automatically load this data alongside existing documents")
    print("   2. Test with fee-related questions like:")
    print("      - 'What is the fee for CS program?'")
    print("      - 'How much is the admission fee?'")
    print("      - 'What are the semester charges?'")


if __name__ == '__main__':
    main()
