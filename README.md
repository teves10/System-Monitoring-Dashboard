# System Monitoring Dashboard

A lightweight system resource monitoring dashboard built with ***Bash, Cron, Python, and HTML/CSS***.
It collects CPU, memory, disk, and network stats, logs them, and generates a simple HTML report you can open in any browser.

## Features

* Monitors CPU, Memory, Disk, Network usage.

* Stores metrics in rotating logs.

* Generates a dashboard in HTML/CSS (no server needed).

* Runs automatically with Cron jobs.

* Minimal dependencies: works on any Linux system with Bash + Python3.

## Project Structure
```bash
~/sysmon/
├── logs/               # Metrics log storage
│   └── metrics.log
├── reports/            # HTML reports
│   └── dashboard.html
├── monitor.sh          # Bash script for collecting metrics
├── report.py           # Python script to generate HTML dashboard
└── README.md           # This file
```

## Setup Instructions
### 1. Clone or create project folder
```bash
mkdir -p ~/sysmon/logs ~/sysmon/reports
cd ~/sysmon
```

### 2. Add Bash monitoring script

Create monitor.sh:

```bash
#!/bin/bash
LOG_DIR=~/sysmon/logs
DATE=$(date +"%Y-%m-%d %H:%M:%S")

CPU=$(top -bn1 | grep "Cpu(s)" | awk '{print 100 - $8"%"}')
MEM=$(free -m | awk '/Mem:/ {printf "%.2f%%", $3/$2*100}')
DISK=$(df -h / | awk 'NR==2 {print $5}')
NET=$(ifstat 1 1 | awk 'NR==3 {print "In:"$1"KB/s Out:"$2"KB/s"}')

echo "$DATE | CPU: $CPU | MEM: $MEM | DISK: $DISK | NET: $NET" >> $LOG_DIR/metrics.log
```

Make it executable:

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

### 4. Open in browser:

```bash
xdg-open ~/sysmon/reports/dashboard.html
```



## Requirements

* Bash (default on Linux)

* Python 3.x

* Cron (pre-installed on most Linux systems)

* `ifstat` (for network monitoring) → install with:

```bash
sudo apt install ifstat -y
```
