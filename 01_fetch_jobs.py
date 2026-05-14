import requests
import pandas as pd
from dotenv import load_dotenv
import os 

# Calling API details from the .env file
load_dotenv()
APP_ID = os.getenv("ADZUNA_APP_ID")
API_KEY = os.getenv("ADZUNA_API_KEY")

SEARCH_TERMS = [
    "data engineer",
    "data analyst",
    "data scientist",
    "analytics engineer",
    "business intelligence",
    "business analyst",
    "machine learning engineer",
    "artificial intelligence engineer",
    "AI engineer",
    "MLops engineer",
    "LLM engineer",

]

BASE_URL = "https://api.adzuna.com/v1/api/jobs/gb/search"

# Fetching jobs from adzuna 
all_jobs = []

for term in SEARCH_TERMS:
    print(f"Fetching jobs for: {term}.....")

    params = {
        "app_id": APP_ID,
        "app_key": API_KEY,
        "results_per_page": 50,
        "what": term,
        "where": "UK",
        "content-type": "application/json"
    }
    for page in range(1, 4):
        response = requests.get(f"{BASE_URL}/{page}", params=params)

        if response.status_code == 200:
            data = response.json()
            jobs = data.get("results", [])
            
            for job in jobs:
                all_jobs.append({
                    "title": job.get("title"),
                    "company": job.get("company", {}).get("display_name"),
                    "location": job.get("location", {}).get("display_name"),
                    "salary_min": job.get("salary_min"),
                    "salary_max":job.get("salary_max"),
                    "description": job.get("description"),
                    "search_term": term,
                    "created": job.get("created")
                    
                    })
                
                print(f"Got {len(jobs)} jobs for '{term}'")
                
            else :
                print(f"Error for '{term}': {response.status_code}")

#  Save to csv
df = pd.DataFrame(all_jobs)
print(f"\n Total jobs collected:  {len(df)}")
print(df.head())

df.to_csv("data/raw/uk_jobs_raw.csv", index=False)
print("/n Saved to data/raws/uk_jobs_raw.csv")