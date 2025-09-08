#!/usr/bin/env python3
# export_json.py - convert last N entries of metrics.log into metrics.json

import os, re, json
from pathlib import Path

LOG_FILE = Path.home() / "sysmon/logs/metrics.log"
OUT_FILE = Path.home() / "sysmon/reports/metrics.json"
N = 288  # number of recent samples to include (e.g. ~24h at 5-min intervals)

PAT = re.compile(
    r"^(?P<ts>[^|]+)\s*\|\s*CPU:\s*(?P<cpu>[\d\.]+)%\s*\|\s*MEM:\s*(?P<mem>[\d\.]+)%\s*\|\s*DISK:\s*(?P<disk>[\d\.]+)%\s*\|\s*NET:\s*In:(?P<in>[\d\.]+)KB/s\s*Out:(?P<out>[\d\.]+)KB/s",
)

def parse_last_lines(path, n):
    if not path.exists():
        return []
    with open(path, "r") as f:
        lines = f.readlines()[-n:]
    items = []
    for line in lines:
        m = PAT.search(line.strip())
        if not m:
            continue
        d = m.groupdict()
        items.append({
            "ts": d["ts"].strip(),
            "cpu": float(d["cpu"]),
            "mem": float(d["mem"]),
            "disk": float(d["disk"]),
            "net_in_kb": float(d["in"]),
            "net_out_kb": float(d["out"]),
        })
    return items

if __name__ == "__main__":
    data = parse_last_lines(LOG_FILE, N)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_FILE, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Wrote {len(data)} points to {OUT_FILE}")
