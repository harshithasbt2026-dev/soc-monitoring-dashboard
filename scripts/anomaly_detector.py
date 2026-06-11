import pandas as pd

df = pd.read_csv("../logs/sample_logs.csv")

failed = df[df["status"] == "failed"]

grouped = failed.groupby("ip").size()

print("\n=== SECURITY ALERTS ===\n")

for ip, count in grouped.items():
    if count >= 5:
        print(f"ALERT: Possible Brute Force Attack from {ip}")
        print(f"Failed Attempts: {count}")