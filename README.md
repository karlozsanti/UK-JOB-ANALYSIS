# UK Data & AI Job Market 2026: Where The Money and Skills Are

## Dashboard Preview

### Page 1- The Landscape
![alt text](output/dashboard_page1.png)

### Page 2- The SKills War
![alt text](output/dashboard_page2.png)

### Page 3 - Follow The Money
![alt text](output/dashboard_page3.png)

## Project Overview
As someone actively job searching in the UK data industry, I wanted to go beyond browsing job boards and actually analyse the market with data. This project collects real UK job listings via the Adzuna Jobs API and answers the questions every aspiring data professional is asking:

- What skills do employers actually want?
- Which roles pay the most?
- Where are the jobs located?
- Is AI really taking over from traditional data skills?


## The Story Behind the Data
The UK data job market in 2026 is at a crossroads. Traditional roles like Data Analyst and Business Analyst still dominate hiring volume — but AI and ML roles are commanding significantly higher salaries.

The question isn't whether to learn AI skills or adopt it into your every day life in form possible. The data shows the answer is already clear.

## What I Built Step by Step

### Step 1  Data Collection via API
Rather than downloading a static dataset, I built a Python script to pull live job listings directly from the Adzuna Jobs API which is a legitimate public API for job market data.

I collected listings across 11 job categories:
- Data Engineer, Data Analyst, Data Scientist
- Analytics Engineer, Business Intelligence
- Business Analyst, AI Engineer
- Machine Learning Engineer, MLOps Engineer
- LLM Engineer, Artificial Intelligence Engineer

### Total jobs collected: 1,574

### Step 2: Data Cleaning
Removed 65 duplicate listings and standardised location and salary fields, leaving 1,509 clean records.

### Step 3: Skills Extraction
Built a Natural Language Processing script that searched every job description for 38 technical skills, from Python and SQL to LLM and MLOps. Each skill was flagged as present or absent in each job listing.

### Step 4: Analysis
Answered five key questions:
1. Which skills appear most in UK data job listings?
2. Which roles pay the most?
3. Where are the jobs located across the UK?
4. What is the salary range per role?
5. Which companies pay the highest salaries?

### Step 5: Visualisation
Built a 3 page interactive Power BI dashboard:
- **The Landscape**:  market overview and KPI cards
- **The Skills War**: skills demand analysis
- **Follow The Money**: salary deep dive



## Key Findings

### Finding 1: AI & ML Skills Dominate
AI & ML skills account for 40% of all skill mentions in UK data job listings which is nearly double Traditional skills at 19%. Machine Learning alone appears in 165 job descriptions.

### Finding 2: MLOps Engineers Earn Almost Double Data Analysts
The salary gap between the highest and lowest paid data roles is dramatic:
- MLOps Engineer — £78,269 average
- LLM Engineer — £76,615 average  
- Data Engineer — £74,968 average
- Data Analyst — £41,361 average

### Finding 3: London Dominates But Regions Are Growing
Central London has the most listings with 110 jobs, but Greater Manchester and South West England both have 49 listings each showing regional opportunities are real and growing.

### Finding 4: Data Engineer Is the Sweet Spot
Data Engineer offers the best combination of high salary (£74,968) AND high job availability (150 listings) making it the most attractive target role for anyone entering the data industry. Cause even though most companies needs to move completely to the use of AI , They still need the data to be AI ready , which is where the data engineers comes in.

### Finding 5: 47% of Roles Don't Require a Degree
Nearly half of all data job listings make no mention of degree requirements, skills and portfolio matter more than formal qualifications.



## Tech Stack
- **Python** for data collection and transformation
- **Requests**  for API calls to Adzuna Jobs API
- **Pandas** for data cleaning and analysis
- **SQLite** for local database storage
- **Power BI** for interactive dashboard

## Data Source
- **Adzuna Jobs API** — https://developer.adzuna.com
- Data collected April 2026
- 1,509 UK job listings across 11 data and AI roles

## Project Structure

    uk-jobs-analysis/
    │
    ├── data/
    │   ├── raw/              Raw API data
    │   └── processed/         Cleaned and analysed data
    │
    ├── output/                SQLite database and dashboard
    ├── 01_fetch_jobs.py       Extract — API data collection
    ├── 02_clean.py            Transform — data cleaning
    ├── 03_skills_extract.py   Skills NLP extraction
    ├── 04_analyse.py          Analysis and insights
    ├── 05_skills_category.py  Skills categorisation
    └── README.md

## How to Run
1. Clone this repository
2. Get a free API key from https://developer.adzuna.com
3. Create a .env file with your credentials:
   ADZUNA_APP_ID=your_app_id
   ADZUNA_API_KEY=your_api_key
4. Install dependencies:
   pip install requests pandas python-dotenv sqlalchemy
5. Run scripts in order:
   python 01_fetch_jobs.py
   python 02_clean.py
   python 03_skills_extract.py
   python 04_analyse.py
   python 05_skills_category.py
6. Open output/uk_jobs_dashboard.pbix in Power BI Desktop

## Author
Patrick Onyeweke
Aspiring Data & AI Engineer | Python | SQL | Power BI
Building projects based on data and AI