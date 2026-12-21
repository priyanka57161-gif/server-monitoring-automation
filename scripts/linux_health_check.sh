
#!/bin/bash

# Linux Server Health Check Automation

echo "=================================="
echo "       LINUX SERVER HEALTH"
echo "=================================="

echo ""
echo "Hostname:"
hostname

echo ""
echo "Current Date and Time:"
date

echo ""
echo "System Uptime:"
uptime

echo ""
echo "CPU Load:"
cat /proc/loadavg

echo ""
echo "Memory Usage:"
free -h

echo ""
echo "Disk Usage:"
df -h

echo ""
echo "Top Running Processes:"
ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 6

echo ""
echo "Linux Health Check Completed."
