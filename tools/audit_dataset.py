"""Audit and clean the FAQ dataset."""
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_duplicates(df):
    """Find exact and near-duplicate questions."""
    print("\n🔍 Finding duplicates...")
    
    # Exact duplicates
    exact_dupes = df[df.duplicated(subset=['question'], keep=False)]
    if len(exact_dupes) > 0:
        print(f"⚠️  Found {len(exact_dupes)} exact duplicate questions:")
        for q in exact_dupes['question'].unique():
            count = (df['question'] == q).sum()
            print(f"  - '{q}' appears {count} times")
    else:
        print("✅ No exact duplicates")
    
    # Near-duplicates (high similarity)
    print("\n🔍 Finding near-duplicates (similarity > 0.95)...")
    vectorizer = TfidfVectorizer(ngram_range=(1,2), max_features=5000)
    vectors = vectorizer.fit_transform(df['question'].str.lower())
    sim_matrix = cosine_similarity(vectors)
    
    near_dupes = []
    for i in range(len(df)):
        for j in range(i+1, len(df)):
            if sim_matrix[i, j] > 0.95:
                near_dupes.append((i, j, sim_matrix[i, j], df.iloc[i]['question'], df.iloc[j]['question']))
    
    if near_dupes:
        print(f"⚠️  Found {len(near_dupes)} near-duplicate pairs:")
        for i, j, score, q1, q2 in near_dupes[:10]:  # show first 10
            print(f"  - [{score:.3f}] '{q1}' ≈ '{q2}'")
        if len(near_dupes) > 10:
            print(f"  ... and {len(near_dupes) - 10} more")
    else:
        print("✅ No near-duplicates found")
    
    return exact_dupes, near_dupes


def check_quality(df):
    """Check data quality issues."""
    print("\n📊 Data quality checks...")
    
    # Empty/null values
    null_q = df['question'].isnull().sum()
    null_a = df['answer'].isnull().sum()
    empty_q = (df['question'].str.strip() == '').sum()
    empty_a = (df['answer'].str.strip() == '').sum()
    
    print(f"  Null questions: {null_q}")
    print(f"  Null answers: {null_a}")
    print(f"  Empty questions: {empty_q}")
    print(f"  Empty answers: {empty_a}")
    
    # Very short questions/answers
    short_q = (df['question'].str.len() < 10).sum()
    short_a = (df['answer'].str.len() < 20).sum()
    print(f"  Very short questions (<10 chars): {short_q}")
    print(f"  Very short answers (<20 chars): {short_a}")
    
    # Very long questions/answers
    long_q = (df['question'].str.len() > 200).sum()
    long_a = (df['answer'].str.len() > 2000).sum()
    print(f"  Very long questions (>200 chars): {long_q}")
    print(f"  Very long answers (>2000 chars): {long_a}")
    
    # Check for non-printable characters
    weird_chars = df['question'].str.contains(r'[\x00-\x08\x0b-\x0c\x0e-\x1f]', regex=True).sum()
    print(f"  Questions with non-printable chars: {weird_chars}")
    
    return {
        'nulls': null_q + null_a,
        'empty': empty_q + empty_a,
        'too_short': short_q + short_a,
        'too_long': long_q + long_a,
        'weird_chars': weird_chars
    }


def suggest_improvements(df):
    """Suggest improvements to the dataset."""
    print("\n💡 Suggestions for improvement:")
    
    # Check language distribution
    if 'language' in df.columns:
        lang_counts = df['language'].value_counts()
        print(f"\n  Language distribution:")
        for lang, count in lang_counts.items():
            pct = count / len(df) * 100
            print(f"    {lang}: {count} ({pct:.1f}%)")
    
    # Check answer lengths
    avg_len = df['answer'].str.len().mean()
    print(f"\n  Average answer length: {avg_len:.0f} characters")
    
    # Suggest topics
    print("\n  Consider adding more Q&A for:")
    keywords = ['scholarship', 'hostel', 'deadline', 'admission', 'fee', 'program']
    for kw in keywords:
        count = df['question'].str.lower().str.contains(kw).sum()
        print(f"    {kw}: {count} questions")
    
    print("\n  📝 Recommendations:")
    print("    1. Add paraphrased versions of popular questions")
    print("    2. Normalize text formatting (consistent capitalization, punctuation)")
    print("    3. Add metadata tags for better categorization")
    print("    4. Enrich with more Urdu/Roman Urdu variations")
    print("    5. Add follow-up Q&A pairs for complex topics")


def main():
    csv_path = Path('data/Chatbot_Dataset_bilingual.csv')
    
    if not csv_path.exists():
        print(f"ERROR: {csv_path} not found")
        return
    
    print("="*80)
    print("📚 FAQ Dataset Audit & Quality Check")
    print("="*80)
    
    df = pd.read_csv(csv_path)
    print(f"\n📊 Dataset size: {len(df)} Q&A pairs")
    print(f"📊 Columns: {list(df.columns)}")
    
    # Find duplicates
    exact_dupes, near_dupes = find_duplicates(df)
    
    # Quality checks
    issues = check_quality(df)
    
    # Suggestions
    suggest_improvements(df)
    
    # Summary
    print("\n" + "="*80)
    print("📊 SUMMARY")
    print("="*80)
    total_issues = sum(issues.values())
    if total_issues == 0:
        print("✅ Dataset is clean! No major issues found.")
    else:
        print(f"⚠️  Found {total_issues} potential issues")
        print("💡 Review the output above and consider running a cleanup script.")
    
    print("\n🔧 Next steps:")
    print("  1. Review duplicates and remove/merge as needed")
    print("  2. Fix any quality issues (nulls, empty values, etc.)")
    print("  3. Run tools/generate_embeddings.py for better semantic matching")
    print("  4. Consider adding more Q&A pairs based on suggestions")


if __name__ == '__main__':
    main()
