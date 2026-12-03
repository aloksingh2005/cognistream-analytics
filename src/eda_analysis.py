import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_developer_activity.csv")

print("========== COGNISTREAM EDA ==========")

# 1. Total developer sessions
print("\nTotal Sessions:", len(df))

# 2. Total coding hours
total_hours = df["duration_minutes"].sum() / 60
print("Total Coding Hours:", round(total_hours, 2))

# 3. Average session duration
avg_duration = df["duration_minutes"].mean()
print("Average Session Duration:", round(avg_duration, 2), "minutes")

# 4. Developer-wise coding time
print("\nDeveloper-wise Coding Hours:")
coding_hours = df.groupby("developer_id")["duration_minutes"].sum() / 60
print(coding_hours.round(2))

# 5. Developer-wise interruptions
print("\nDeveloper-wise Interruptions:")
interruptions = df.groupby("developer_id")["interruptions"].sum()
print(interruptions)

# 6. Total commits
print("\nTotal Commits:", df["commits"].sum())

# 7. Total pull requests
print("Total Pull Requests:", df["pull_requests"].sum())

# 8. Total Slack notifications
print("Total Slack Notifications:", df["slack_notifications"].sum())

# 9. Average interruptions per session
print(
    "Average Interruptions per Session:",
    round(df["interruptions"].mean(), 2)
)

# 10. Developer summary
print("\nDeveloper Summary:")
summary = df.groupby("developer_id").agg({
    "duration_minutes": "sum",
    "interruptions": "sum",
    "commits": "sum",
    "slack_notifications": "sum"
})

print(summary)