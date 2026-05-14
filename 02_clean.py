import pandas as pd 

df = pd.read_csv("data/raw/uk_jobs_raw.csv")

print(f"Raw data shape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")
print(f"Missing values:\n{df.isnull().sum()}")

# Clean Job Titles
df['job_category'] = df['search_term'].str.title()

# Clean Location
df['city'] = df['location'].str.split(',').str[-1].str.strip()

# Clean Salary
# Calculate mid salary where both min and max are available
df['salary_mid'] = (df['salary_min'] + df['salary_max']) / 2

# Drop rows where both salary fields are missing 
df_with_salary = df.dropna(subset=['salary_min', 'salary_max'], how='all')
print(f"\nJobs with salary data: {len(df_with_salary)} out of {len(df)}")

#  Clean Description
# Remove whitespace from description
df['description'] = df['description'].str.strip()

# Remove duplicates 
before = len(df)
df = df.drop_duplicates(subset=['title', 'company', 'location', 'description'])
after = len(df)
print(f"\nDuplicates removed: {before - after}")
print(f"Cleaned data shape: {df.shape}")


df.to_csv("data/processed/uk_jobs_clean.csv", index=False)  
print("\n Saved to data/processed/uk_jobs_clean.csv")