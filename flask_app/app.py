from flask import Flask, render_template, jsonify, Response
import re, os
from pathlib import Path
from datetime import datetime
import json
try:
    import matplotlib.pyplot as plt
    from io import BytesIO
    MATPLOTLIB_AVAILABLE = True
except Exception:
    MATPLOTLIB_AVAILABLE = False

LOG = Path.home() / "sysmon/logs/metrics.log"
app = Flask(__name__, static_folder=None, template_folder="templates")

LINE_RE = re.compile(r"^(?P<ts>[^|]+)\s*\|\s*CPU:\s*(?P<cpu>[\d\.]+)%\s*\|\s*MEM:\s*(?P<mem>[\d\.]+)%\s*\|\s*DISK:\s*(?P<disk>[\d\.]+)%\s*\|\s*NET:\s*In:(?P<in>[\d\.]+)KB/s\s*Out:(?P<out>[\d\.]+)KB/s")

def parse_logs(limit=288):
    if not LOG.exists():
        return []
    with open(LOG, "r") as f:
        lines = f.readlines()[-limit:]
    out = []
    for l in lines:
        m = LINE_RE.search(l)
        if not m: continue
        g = m.groupdict()
        out.append({
            "ts": g["ts"].strip(),
            "cpu": float(g["cpu"]),
            "mem": float(g["mem"]),
            "disk": float(g["disk"]),
            "net_in_kb": float(g["in"]),
            "net_out_kb": float(g["out"]),
        })
    return out

@app.route("/metrics")
def metrics():
    return jsonify(parse_logs())

@app.route("/")
def index():
    return render_template("index.html")  # we will create this in templates/

@app.route("/plot.png")
def plot_png():
    if not MATPLOTLIB_AVAILABLE:
        return Response("matplotlib not installed", status=500)
    data = parse_logs()
    if not data:
        return Response("no data", status=404)
    ts = [datetime.strptime(d["ts"], "%Y-%m-%d %H:%M:%S") for d in data]
    cpu = [d["cpu"] for d in data]
    mem = [d["mem"] for d in data]

    plt.figure(figsize=(10,3))
    plt.plot(ts, cpu, label="CPU %")
    plt.plot(ts, mem, label="Memory %")
    plt.legend()
    plt.tight_layout()
    buf = BytesIO()
    plt.savefig(buf, format="png", dpi=100)
    buf.seek(0)
    plt.close()
    return Response(buf.read(), mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
