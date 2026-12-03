import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned data
df = pd.read_csv("data/cleaned_developer_activity.csv")

# Create dashboard folder if needed
Path("dashboard").mkdir(exist_ok=True)

# Developer summary
summary = df.groupby("developer_id").agg({
    "duration_minutes": "sum",
    "interruptions": "sum"
})

# Chart 1: Coding hours
plt.figure(figsize=(9, 5))
(summary["duration_minutes"] / 60).plot(
    kind="bar", title="Developer-wise Coding Hours"
)
plt.ylabel("Hours")
plt.xlabel("Developer")
plt.tight_layout()
plt.savefig("dashboard/coding_hours.png")
plt.show()

# Chart 2: Interruptions
plt.figure(figsize=(9, 5))
summary["interruptions"].plot(
    kind="bar", title="Developer-wise Interruptions"
)
plt.ylabel("Total Interruptions")
plt.xlabel("Developer")
plt.tight_layout()
plt.savefig("dashboard/interruptions.png")
plt.show()

# Chart 3: Slack notifications vs interruptions
plt.figure(figsize=(9, 5))
plt.scatter(
    df["slack_notifications"],
    df["interruptions"]
)
plt.title("Slack Notifications vs Interruptions")
plt.xlabel("Slack Notifications")
plt.ylabel("Interruptions")
plt.tight_layout()
plt.savefig("dashboard/slack_vs_interruptions.png")
plt.show()

print("All three charts created successfully!")