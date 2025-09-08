import os
from datetime import datetime

LOG_FILE = os.path.expanduser("~/sysmon/logs/metrics.log")
REPORT_FILE = os.path.expanduser("~/sysmon/reports/dashboard.html")

def parse_logs():
    data = []
    with open(LOG_FILE, "r") as f:
        for line in f.readlines()[-50:]: 
            parts = line.strip().split(" | ")
            if len(parts) == 5:
                ts, cpu, mem, disk, net = parts
                data.append((ts, cpu, mem, disk, net))
    return data

def generate_html(data):
    html = """
    <html>
    <head>
        <title>System Monitoring Dashboard</title>
        <style>
            body {{ font-family: Arial, sans-serif; background: #f4f4f9; padding: 20px; }}
            h1 {{ color: #333; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ border: 1px solid #ccc; padding: 8px; text-align: center; }}
            th {{ background: #222; color: #fff; }}
            tr:nth-child(even) {{ background: #eee; }}
        </style>
    </head>
    <body>
        <h1>System Monitoring Dashboard</h1>
        <p>Last updated: {}</p>
        <table>
            <tr><th>Timestamp</th><th>CPU</th><th>Memory</th><th>Disk</th><th>Network</th></tr>
    """.format(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    for ts, cpu, mem, disk, net in data:
        html += f"<tr><td>{ts}</td><td>{cpu}</td><td>{mem}</td><td>{disk}</td><td>{net}</td></tr>"

    html += """
        </table>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    logs = parse_logs()
    html_content = generate_html(logs)
    with open(REPORT_FILE, "w") as f:
        f.write(html_content)
    print(f"Report generated: {REPORT_FILE}")
