"""Clean the FAQ dataset by removing duplicates and fixing quality issues."""
import pandas as pd
from pathlib import Path
from datetime import datetime


def backup_dataset(csv_path):
    """Create a backup before cleaning."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = csv_path.parent / f"{csv_path.stem}_BACKUP_{timestamp}.csv"
    df = pd.read_csv(csv_path)
    df.to_csv(backup_path, index=False)
    print(f"✅ Created backup: {backup_path}")
    return df


def clean_duplicates(df):
    """Remove exact duplicate questions, keeping first occurrence."""
    print("\n🧹 Cleaning duplicates...")
    initial_size = len(df)
    
    # Keep first occurrence of each question
    df_clean = df.drop_duplicates(subset=['question'], keep='first')
    
    removed = initial_size - len(df_clean)
    print(f"  Removed {removed} duplicate questions")
    print(f"  Dataset size: {initial_size} → {len(df_clean)}")
    
    return df_clean


def fix_quality_issues(df):
    """Fix various quality issues."""
    print("\n🔧 Fixing quality issues...")
    
    # Strip whitespace
    df['question'] = df['question'].str.strip()
    df['answer'] = df['answer'].str.strip()
    
    # Remove empty rows
    before = len(df)
    df = df[(df['question'] != '') & (df['answer'] != '')]
    if len(df) < before:
        print(f"  Removed {before - len(df)} empty rows")
    
    # Normalize common greetings (merge similar ones)
    greeting_map = {
        'Salam': 'Salam',
        'Salam o Alaikum': 'Salam',
        'Assalam o Alaikum': 'Salam',
        'Hi': 'Hi',
        'Hello': 'Hi'
    }
    
    # Don't actually merge greetings - they need different responses
    # Just note them
    greetings = df[df['question'].isin(greeting_map.keys())]
    if len(greetings) > 0:
        print(f"  Note: {len(greetings)} greeting variations found (kept for multilingual support)")
    
    # Ensure language column exists
    if 'language' not in df.columns:
        print("  Added missing 'language' column (defaulting to 'english')")
        df['language'] = 'english'
    
    # Fill missing language tags
    missing_lang = df['language'].isnull().sum()
    if missing_lang > 0:
        print(f"  Fixed {missing_lang} missing language tags")
        df.loc[df['language'].isnull(), 'language'] = 'english'
    
    return df


def sort_dataset(df):
    """Sort dataset for better organization."""
    print("\n📋 Sorting dataset...")
    
    # Sort by language first, then question length
    df['_q_len'] = df['question'].str.len()
    df = df.sort_values(['language', '_q_len'])
    df = df.drop(columns=['_q_len'])
    
    print("  Sorted by language and question length")
    return df


def main():
    csv_path = Path('data/Chatbot_Dataset_bilingual.csv')
    
    if not csv_path.exists():
        print(f"ERROR: {csv_path} not found")
        return
    
    print("="*80)
    print("🧹 FAQ Dataset Cleanup")
    print("="*80)
    
    # Backup original
    df = backup_dataset(csv_path)
    print(f"\n📊 Original dataset: {len(df)} Q&A pairs")
    
    # Clean duplicates
    df = clean_duplicates(df)
    
    # Fix quality issues
    df = fix_quality_issues(df)
    
    # Sort for organization
    df = sort_dataset(df)
    
    # Save cleaned dataset
    df.to_csv(csv_path, index=False)
    print(f"\n✅ Cleaned dataset saved: {csv_path}")
    print(f"📊 Final size: {len(df)} Q&A pairs")
    
    # Summary
    print("\n" + "="*80)
    print("📊 CLEANUP SUMMARY")
    print("="*80)
    print("✅ Removed duplicates")
    print("✅ Fixed quality issues")
    print("✅ Sorted dataset")
    print("\n🔧 Next steps:")
    print("  1. Review the cleaned dataset")
    print("  2. Run tools/audit_dataset.py again to verify")
    print("  3. Consider running tools/generate_embeddings.py for better semantic search")
    print(f"  4. Backup saved at: {csv_path.parent}/Chatbot_Dataset_bilingual_BACKUP_*.csv")


if __name__ == '__main__':
    main()
