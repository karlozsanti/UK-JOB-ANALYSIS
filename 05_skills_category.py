import pandas as pd

# Load skill counts
skill_counts = pd.read_csv("data/processed/skills_counts.csv")

# Rename columns for clarity
skill_counts.columns = ['skill', 'count']

print(skill_counts)

# ── Label each skill as AI or Traditional ─────────────────
ai_skills = [
    "machine learning",
    "artificial intelligence", 
    "deep learning",
    "llm",
    "mlops",
    "nlp",
    "computer vision",
    "pytorch",
    "tensorflow",
    "keras",
    "scikit-learn"
]

traditional_skills = [
    "python",
    "sql",
    "excel",
    "power bi",
    "tableau",
    "r",
    "sas",
    "data visualization",
    "data mining",
    "data warehousing"
]

cloud_skills = [
    "aws",
    "azure",
    "gcp",
    "databricks",
    "snowflake",
    "spark",
    "hadoop",
    "kubernetes",
    "docker"
]

engineering_skills = [
    "dbt",
    "airflow",
    "etl",
    "git",
    "scala",
    "data engineering",
    "big data"
]

# ── Assign category to each skill ─────────────────────────
def categorise_skill(skill):
    if skill in ai_skills:
        return "AI & ML"
    elif skill in traditional_skills:
        return "Traditional"
    elif skill in cloud_skills:
        return "Cloud & Engineering"
    elif skill in engineering_skills:
        return "Data Engineering"
    else:
        return "Other"

skill_counts['category'] = skill_counts['skill'].apply(categorise_skill)

# ── Group by category ──────────────────────────────────────
category_totals = skill_counts.groupby('category')['count'].sum().sort_values(ascending=False)

print("\n=== SKILL CATEGORY TOTALS ===")
print(category_totals)

# ── Save ───────────────────────────────────────────────────
skill_counts.to_csv("data/processed/skill_counts_categorised.csv", index=False)
category_totals.to_csv("data/processed/skill_category_totals.csv")

print("\n✅ Saved to data/processed/")