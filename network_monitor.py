
# Import required Python libraries

import subprocess
import platform
import time
import csv
import os
import socket
from datetime import datetime


# Function to check network connectivity

def check_device(ip_address):

    # Check whether the computer is running Windows
    if platform.system().lower() == "windows":
        command = ["ping", "-n", "1", "-w", "2000", ip_address]
    else:
        command = ["ping", "-c", "1", "-W", "2", ip_address]

    # Execute the ping command
    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    # Get current date and time
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Check whether the ping was successful
    if result.returncode == 0:

        ping_output = result.stdout

        if "time=" in ping_output:
            parts = ping_output.split("time=")
            response_time = parts[1].split("ms")[0]

        elif "time<" in ping_output:
            response_time = "<1"

        else:
            response_time = "N/A"

        status = "ONLINE"

    else:
        response_time = "N/A"
        status = "OFFLINE"

    # Display monitoring results
    print(f"{timestamp} | {ip_address} | {status} | {response_time} ms")

    # Save monitoring results in CSV
    file_name = "network_log.csv"

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)

        if os.path.getsize(file_name) == 0:
            writer.writerow(["Timestamp", "Type", "Target", "Status", "Result"])

            writer.writerow([timestamp, "DEVICE", ip_address, status, response_time])


# Function to check DNS resolution


def check_dns(domain):

    print(f"\nChecking DNS: {domain}")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        ip_address = socket.gethostbyname(domain)

        status = "SUCCESS"
        result = ip_address

        print("DNS Status: SUCCESS")
        print("Resolved IP:", ip_address)

    except socket.gaierror:

        status = "FAILED"
        result = "N/A"

        print("DNS Status: FAILED")

    # Save DNS monitoring results in CSV
    file_name = "network_log.csv"

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)

        if os.path.getsize(file_name) == 0:
            writer.writerow(["Timestamp", "Type", "Target", "Status", "Result"])

        writer.writerow([timestamp, "DNS", domain, status, result])


# List of devices to monitor

devices = [
    "8.8.8.8",
    "1.1.1.1",
    "192.168.0.1" 
]


# Display project heading

print("NETWORK MONITORING SYSTEM")
print("Press CTRL + C to stop monitoring")
print("-" * 75)


# Run monitoring continuously

try:

    while True:

        # Display monitoring time
        print("\nMonitoring Time:", datetime.now())

        # Check every device in the list
        for device in devices:
            check_device(device)

        # Perform DNS monitoring
        print("\nDNS MONITORING")

        check_dns("google.com")
        check_dns("youtube.com")
        check_dns("microsoft.com")

        # Print separator
        print("-" * 75)

        # Wait 10 seconds before next monitoring cycle
        time.sleep(10)


# Stop the program safely when CTRL + C is pressed

except KeyboardInterrupt:

    print("\nMonitoring stopped.")
