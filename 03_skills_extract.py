import pandas as pd 

df = pd.read_csv("data/processed/uk_jobs_clean.csv")

SKILLS = [  "python", "sql", "r", "excel", "tableau", "power bi", "sas", "spark", "hadoop", "aws",
            "azure", "gcp","tensorflow", "pytorch", "scikit-learn", "keras", "nlp", "computer vision", 
            "deep learning", "data visualization", "data mining", "big data","data warehousing", "etl", 
            "data engineering", "data science", "machine learning", "artificial intelligence", "mlops",
              "llm","dbt", "airflow", "docker", "kubernetes", "git", "scala", "snowflake", "databricks"
]

#  Search descriptions for each skills
print("Extracting skills from job descriptions...")

for skill in SKILLS:
    df[f"skill_{skill.replace(' ', '_')}"] = df['description'].str.lower().str.contains(r'\b'  + skill + r'\b', na=False, regex=True).astype(int)

# Count how many times each skill appears
skill_columns = [col for col in df.columns if col.startswith("skill_")]
skills_counts = df[skill_columns].sum().sort_values(ascending=False)

#  Clean skill names for better readability
skills_counts.index = skills_counts.index.str.replace("skill_", "").str.replace("_", " ")

print("\nTop  Skills in UK DATA & AI JOBS :")
print(skills_counts)

#  Save results to csv
df.to_csv("data/processed/uk_jobs_with_skills.csv", index=False)
skills_counts.to_csv("data/processed/skills_counts.csv", header=["count"])


print("\nSkills extraction completed.")