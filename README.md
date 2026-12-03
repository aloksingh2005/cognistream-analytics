📊 CogniStream – Developer Flow-State & Cognitive Load Analytics

CogniStream is a data analytics project designed to explore developer activity, coding patterns, interruptions, and workflow behaviour using Python, SQL, and Streamlit.

The project transforms developer activity data into meaningful insights through data cleaning, exploratory data analysis, SQL queries, and an interactive dashboard.

«Note: This project uses synthetic sample data for demonstration and portfolio purposes. Its metrics describe recorded activity patterns and are not scientifically validated measurements of cognitive load or productivity.»

🎯 Project Objectives

- Analyze developer coding sessions and working patterns.
- Measure coding hours and session duration.
- Explore interruptions and communication activity.
- Compare activity across developers.
- Present insights through an interactive dashboard.

🛠️ Technologies Used

- Python – Data processing and analysis
- Pandas & NumPy – Data manipulation and dataset generation
- Matplotlib & Seaborn – Data visualization
- SQL & SQLite – Database management and querying
- Streamlit – Interactive dashboard
- Git & GitHub – Version control

📂 Project Structure

cognistream-analytics/
│
├── data/
│   ├── developer_activity.csv
│   └── cleaned_developer_activity.csv
│
├── src/
│   ├── generate_dataset.py
│   ├── clean_data.py
│   ├── eda_analysis.py
│   ├── visualize_data.py
│   ├── load_database.py
│   └── run_sql_analysis.py
│
├── sql/
│   └── analysis_queries.sql
│
├── dashboard/
│   ├── app.py
│   ├── coding_hours.png
│   ├── interruptions.png
│   └── slack_vs_interruptions.png
│
├── requirements.txt
└── README.md

📊 Dataset Overview

The synthetic dataset contains 448 developer activity sessions across five developers over 30 days.

Key columns include:

- "session_id"
- "developer_id"
- "start_time"
- "end_time"
- "duration_minutes"
- "interruptions"
- "commits"
- "pull_requests"
- "slack_notifications"
- "meeting_minutes"

🔍 Analysis Highlights

Metric| Result
Total Sessions| 448
Total Coding Hours| 782.63
Average Session Duration| 104.82 minutes
Total Interruptions| 960
Total Commits| 1,330
Total Pull Requests| 461
Total Slack Notifications| 2,305

Key Findings

- Dev_02 recorded the highest coding time at 170.22 hours.
- Dev_04 recorded the lowest coding time at 135.90 hours.
- Dev_05 had the highest number of interruptions at 214.
- Dev_02 had the lowest number of interruptions at 173.

These are descriptive findings from the generated sample dataset.

📈 Dashboard Features

- Interactive developer filter
- Key Performance Indicators (KPIs)
- Developer-wise performance table
- Coding hours visualization
- Interruptions visualization
- Business insights
- Raw dataset exploration

🚀 How to Run the Project

1. Clone the repository

git clone https://github.com/aloksingh2005/cognistream-analytics.git

2. Navigate to the project folder

cd cognistream-analytics

3. Install dependencies

python -m pip install -r requirements.txt
python -m pip install streamlit

4. Generate the dataset

python src/generate_dataset.py

5. Clean the dataset

python src/clean_data.py

6. Run SQL analysis

python src/load_database.py
python src/run_sql_analysis.py

7. Launch the dashboard

python -m streamlit run dashboard/app.py

💡 Business Value

CogniStream demonstrates how activity data can be transformed into understandable reports and visual insights. Such analysis can help teams explore workflow patterns, identify interruption-heavy periods, and better understand how work activity is distributed.

👨‍💻 Author

Alok Kumar Singh

B.Tech – Computer Science Engineering (2026)

GitHub: "aloksingh2005" (https://github.com/aloksingh2005)

---

⭐ If you find this project interesting, feel free to explore the repository!

## 🖥️ Dashboard Preview

### 1. Dashboard Overview
![Dashboard Overview](./dashboard/dashboard-overview.png)

### 2. Developer Performance
![Developer Performance](./dashboard/developer-performance.png)

### 3. Coding Hours Analysis
![Coding Hours](./dashboard/coding-hours.png)

### 4. Interruptions Analysis
![Interruptions Dashboard](./dashboard/interruptions-dashboard.png)

### 5. Business Insights
![Business Insights](./dashboard/business-insights.png)
