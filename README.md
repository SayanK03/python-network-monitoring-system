
## Dashboard Preview

![Network Monitoring Dashboard](Screenshot_of_NetworkDashboard.png)


# Python-Based Network Monitoring System

A beginner-level networking project developed using Python and Streamlit to monitor network connectivity and DNS resolution.

## Features

- Monitor device connectivity using Ping.
- Detect online and offline status.
- Track ping response time.
- Monitor DNS resolution.
- Record monitoring results in a CSV file.
- Display network monitoring information through a Streamlit dashboard.
- Automatically refresh the dashboard.

## Technologies Used

- Python
- Streamlit
- Pandas
- CSV
- Socket Programming
- Subprocess Module

## Project Files

- `network_monitor.py` – Performs network and DNS monitoring.
- `dashboard.py` – Displays monitoring results.
- `requirements.txt` – Lists required Python libraries.
- `.gitignore` – Excludes unnecessary and private files.

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Start the network monitoring script:

```bash
python network_monitor.py
```

Open another terminal and run the dashboard:

```bash
streamlit run dashboard.py
```

## Project Purpose

This project was developed for learning practical networking concepts, Python programming, and basic network monitoring.
