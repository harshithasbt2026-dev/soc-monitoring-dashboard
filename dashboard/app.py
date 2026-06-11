import streamlit as st
import pandas as pd

df = pd.read_csv("../logs/sample_logs.csv")

st.set_page_config(
    page_title="SOC Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SOC Monitoring Dashboard")

total_events = len(df)
failed_logins = len(df[df["status"] == "failed"])
successful_logins = len(df[df["status"] == "success"])

col1, col2, col3 = st.columns(3)

col1.metric("Total Events", total_events)
col2.metric("Failed Logins", failed_logins)
col3.metric("Successful Logins", successful_logins)

st.subheader("Log Data")
st.dataframe(df)

st.subheader("Events by IP")
st.bar_chart(df["ip"].value_counts())

failed = df[df["status"] == "failed"]
grouped = failed.groupby("ip").size()

st.subheader("Security Alerts")

alert_found = False

for ip, count in grouped.items():
    if count >= 5:
        st.error(
            f"🚨 Possible Brute Force Attack Detected from {ip} ({count} failed logins)"
        )
        alert_found = True

if not alert_found:
    st.success("No anomalies detected.")