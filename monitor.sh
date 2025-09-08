#!/bin/bash

LOG_DIR=~/sysmon/logs
DATE=$(date +"%Y-%m-%d %H:%M:%S")

CPU=$(top -bn1 | grep "Cpu(s)" | awk '{print 100 - $8"%"}')
MEM=$(free -m | awk '/Mem:/ {printf "%.2f%%", $3/$2*100}')
DISK=$(df -h / | awk 'NR==2 {print $5}')
NET=$(ifstat 1 1 | awk 'NR==3 {print "In:"$1"KB/s Out:"$2"KB/s"}')


echo "$DATE | CPU: $CPU | MEM: $MEM | DISK: $DISK | NET: $NET" >> $LOG_DIR/metrics.log
