# System Monitoring Dashboard

A lightweight system resource monitoring dashboard built with ***Bash, Cron, Python, and HTML/CSS***.
It collects CPU, memory, disk, and network stats, logs them, and generates a simple HTML report you can open in any browser.

## Features

* Bash scripts to collect CPU, memory, disk, and network usage.

* Cron jobs to run monitoring at fixed intervals.

* Python parser to process logs and export data into JSON.

* HTML/CSS dashboard to display system metrics.

* Chart.js integration for visual trend analysis.
  
## Project Structure
```bash
/sysmon/
├── logs/                     # Metrics log storage
│   └── metrics.log
├── reports/                  # HTML reports
│   ├── dashboard.html        # Table-based report
│   ├── dashboard_chart.html  # Chart.js standalone dashboard
│   └── metrics.json          # JSON export
├── flask_app/ 
│   ├── templates/
        └── index.html        # Chart.js dashboard
│   ├── app.py                # Flask application
│   ├── requirements.txt
├── monitor.sh                # Bash script for collecting metrics
├── report.py                 # Python script to generate HTML dashboard
├── export_json.py            # Converts metrics.log → metrics.json
└── README.md                 # This file
```

## Setup Instructions
### 1. Clone or create project folder
```bash
mkdir -p ~/sysmon/logs ~/sysmon/reports
cd ~/sysmon
```

### 2. Collect Metrics

Make the script executable:

```bash
chmod +x monitor.sh
```

Test:
```bash
./monitor.sh
tail -n 3 logs/metrics.log
```

### 3. Automate data collection with Cron

Edit crontab:

```bash
crontab -e
```

Add (runs every 5 minutes):

```bash
*/5 * * * * ~/sysmon/monitor.sh
```

### 4. Export to JSON

```bash
python3 export_json.py
```

### 5. Open in browser:

```bash
xdg-open ~/sysmon/reports/dashboard.html
xdg-open ~/sysmon/reports/dashboard_chart.html

```

`reports/dashboard.html` → tables

`reports/dashboard_chart.html` → charts

### 6. Run Flask Web App

Install dependencies:
```bash
cd flask_app
pip install -r requirements.txt
```

Start the server:
```bash
python3 app.py
```

Open your browser:
```bash
http://127.0.0.1:5000
```


## Requirements

* Bash (default on Linux)

* Python 3.8+

* Cron (pre-installed on most Linux systems)

* `ifstat` (for network monitoring) → install with:

```bash
sudo apt install ifstat -y
```
