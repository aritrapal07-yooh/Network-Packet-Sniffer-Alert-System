# Network Packet Sniffer with Alert System

**Author:** Aritra Pal
**Role:** Cyber Crime Investigator and Fraud Analyser
**Project Type:** Cybersecurity / Network Monitoring

## Overview

This project is a Python-based network packet monitoring tool developed for cybersecurity learning and defensive analysis.

It captures basic packet metadata, stores records in an SQLite database, analyzes network traffic, and generates a graphical dashboard.

## Features

- Packet capture using Scapy
- IP address and protocol information
- SQLite database logging
- Basic traffic analysis
- Threshold-based traffic alerts
- Matplotlib traffic dashboard
- JSON packet log generation

## Technologies Used

- Python 3
- Scapy
- SQLite
- Matplotlib
- Kali Linux

## Project Structure

```text
Network-Packet-Sniffer-Alert-System/
├── sniffer.py
├── database.py
├── analyzer.py
├── dashboard.py
├── requirements.txt
├── README.md
├── .gitignore
├── reports/
└── screenshots/
```

## Installation

Update Kali Linux:

```bash
sudo apt update
```

Install dependencies:

```bash
sudo apt install python3-scapy python3-matplotlib sqlite3 git -y
```

## Usage

Initialize the database:

```bash
python3 database.py
```

Start packet capture:

```bash
sudo python3 sniffer.py
```

Analyze captured traffic:

```bash
python3 analyzer.py
```

Generate the dashboard:

```bash
python3 dashboard.py
```

View the dashboard:

```bash
xdg-open reports/traffic_dashboard.png
```

## Output Files

- `reports/packet_log.json`
- `reports/network_traffic.db`
- `reports/alerts.log`
- `reports/traffic_dashboard.png`

## Disclaimer

This project is intended for educational and defensive cybersecurity purposes only. Use it only on your own device or networks where you have explicit permission. Do not capture or share private network traffic.

## Author

**Aritra Pal**
Cybersecurity Student | Ethical Hacking | cyber crime investigation |fraud analyser
