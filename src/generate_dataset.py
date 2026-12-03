import pandas as pd
import numpy as np
import uuid

from datetime import datetime, timedelta

# Make results reproducible
np.random.seed(42)

# Project settings
developers = ["Dev_01", "Dev_02", "Dev_03", "Dev_04", "Dev_05"]

records = []

start_date = datetime(2026, 1, 1)

# Generate 30 days of developer activity
for day in range(30):

    current_date = start_date + timedelta(days=day)

    for developer in developers:

        sessions = np.random.randint(2, 5)

        for session in range(sessions):

            duration = np.random.randint(30, 181)

            interruptions = np.random.poisson(2)

            commits = np.random.poisson(3)

            pull_requests = np.random.poisson(1)

            slack_notifications = np.random.randint(0, 11)

            meeting_minutes = np.random.randint(0, 61)

            start_hour = np.random.randint(9, 17)

            start_time = current_date.replace(
                hour=start_hour,
                minute=np.random.randint(0, 60)
            )

            end_time = start_time + timedelta(minutes=duration)

            records.append({
                "session_id": str(uuid.uuid4()),
                "developer_id": developer,
                "start_time": start_time,
                "end_time": end_time,
                "duration_minutes": duration,
                "interruptions": interruptions,
                "commits": commits,
                "pull_requests": pull_requests,
                "slack_notifications": slack_notifications,
                "meeting_minutes": meeting_minutes
            })

# Create DataFrame
df = pd.DataFrame(records)

# Save dataset
df.to_csv("data/developer_activity.csv", index=False)

print("Dataset generated successfully!")
print("Total records:", len(df))
print(df.head())