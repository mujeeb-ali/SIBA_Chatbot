import pandas as pd

# Read both CSV files
df1 = pd.read_csv('data/Chatbot_Dataset_bilingual.csv')
df2 = pd.read_csv('data/Location_Infrastructure_Admission_Details.csv')

# Merge them
df_merged = pd.concat([df1, df2], ignore_index=True)

# Save to main CSV
df_merged.to_csv('data/Chatbot_Dataset_bilingual.csv', index=False)

print(f'✅ Successfully merged!')
print(f'📊 Total questions now: {len(df_merged)}')
print(f'➕ Added {len(df2)} new location/infrastructure/admission questions')
print(f'\n📋 Previous count: {len(df1)}')
print(f'📋 New additions: {len(df2)}')
print(f'📋 Final count: {len(df_merged)}')
