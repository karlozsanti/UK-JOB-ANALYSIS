import pandas as pd 
import sqlite3

# Load cleaned data
df = pd.read_csv("data/processed/uk_jobs_with_skills.csv")
skills_counts = pd.read_csv("data/processed/skills_counts.csv", index_col=0)

# Insight 1: Average salary by job category
print("\nAverage Salary by Job Category:")
salary_by_category = df.groupby('job_category')['salary_mid'].mean().sort_values(ascending=False)
print(salary_by_category)

# Insight 2: Job count by category
print("\nJob Count by Category:")
job_counts = df['job_category'].value_counts()
print(job_counts)

# Insight 3: Top 10 cities for data Jobs
print("\nTop 10 Cities for Data Jobs:")
top_cities = df['city'].value_counts().head(10)
print(top_cities)

# Insight 4: Salary by category with job count
print("\n Salary and Job Count by Combined:")
summary  = df.groupby('job_category').agg(
    avg_salary=('salary_mid', 'mean'),
    job_count=('title', 'count') 
).round(0).sort_values('avg_salary', ascending=False)
print(summary)

# Save insights to csv
salary_by_category.to_csv("data/processed/salary_by_category.csv")
job_counts.to_csv("data/processed/job_counts_by_category.csv")
top_cities.to_csv("data/processed/top_cities.csv")
summary.to_csv("data/processed/summary.csv")

# Load to SQLite for further analysis
conn = sqlite3.connect("output/uk_jobs_analysis.db")
df.to_sql("uk_jobs", conn, if_exists="replace", index=False)
skills_counts.to_sql("skills_counts", conn, if_exists="replace", index=False)
conn.close()

print("\nAnalysis completed and results saved.")   