
import streamlit as st
import pandas as pd
import os
from streamlit_autorefresh import st_autorefresh

# Dashboard page settings
st.set_page_config(
    page_title="Network Monitoring Dashboard",
    page_icon="🌐",
    layout="wide"
)

# Dashboard heading
st.title("🌐 Network Monitoring Dashboard")
st.caption("Python-Based Network Monitoring System")

# Automatically refresh dashboard every 10 seconds
st_autorefresh(
    interval=10000,
    limit=None,
    key="network_dashboard_refresh"
)

file_name = "network_log.csv"

# Check whether CSV file exists
if os.path.exists(file_name):

    # Read CSV data
    data = pd.read_csv(file_name)

    if not data.empty:

        # Convert timestamp into datetime format
        data["Timestamp"] = pd.to_datetime(
            data["Timestamp"],
            errors="coerce"
        )

        # Get latest record for each device and domain
        latest_data = (
            data.sort_values("Timestamp")
            .groupby(["Type", "Target"], as_index=False)
            .tail(1)
        )

        # Separate device and DNS records
        devices = latest_data[latest_data["Type"] == "DEVICE"]
        dns_records = latest_data[latest_data["Type"] == "DNS"]

        # Calculate device statistics
        total_devices = len(devices)

        online_devices = (devices["Status"] == "ONLINE").sum()

        offline_devices = (devices["Status"] == "OFFLINE").sum()

        # Calculate DNS statistics
        total_domains = len(dns_records)

        dns_success = (dns_records["Status"] == "SUCCESS").sum()

        dns_failed = (dns_records["Status"] == "FAILED").sum()

        # Display device monitoring metrics
        st.subheader("Device Monitoring")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Devices", total_devices)

        col2.metric("Online Devices", online_devices)

        col3.metric("Offline Devices", offline_devices)

        # Display DNS monitoring metrics
        st.subheader("DNS Monitoring")

        col4, col5, col6 = st.columns(3)

        col4.metric("Total Domains", total_domains)

        col5.metric("DNS Success", dns_success)

        col6.metric("DNS Failed", dns_failed)

        # Display device status table
        st.subheader("Device Status")

        if not devices.empty:
            st.dataframe(
                devices[["Timestamp", "Target", "Status", "Result"]],
                use_container_width=True,
                hide_index=True
            )

        # Display DNS status table
        st.subheader("DNS Status")

        if not dns_records.empty:
            st.dataframe(
                dns_records[["Timestamp", "Target", "Status", "Result"]],
                use_container_width=True,
                hide_index=True
            )

        # Prepare response-time chart
        st.subheader("Network Response Time")

        response_data = data[data["Type"] == "DEVICE"].copy()

        response_data["Response Time (ms)"] = pd.to_numeric(
            response_data["Result"].replace("<1", "0.5"),
            errors="coerce"
        )

        chart_data = response_data.pivot_table(
            index="Timestamp",
            columns="Target",
            values="Response Time (ms)",
            aggfunc="last"
        ).sort_index()

        if not chart_data.empty:
            st.line_chart(chart_data)

        # Display monitoring history
        st.subheader("Monitoring History")

        st.dataframe(
            data.sort_values("Timestamp", ascending=False).head(50),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("Your CSV file is empty.")

else:
    st.warning("No monitoring data found. Please run network_monitor.py first.")
