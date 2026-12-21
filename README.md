
# Linux & Windows Server Monitoring and Maintenance Automation

## Project Overview
An automated server monitoring solution designed to collect system health information, perform basic maintenance checks, analyze system resources, and generate health reports across Linux and Windows environments.

## Technologies Used
- Python
- Linux Bash
- Windows PowerShell
- Git and GitHub
- GitHub Actions
- Python Unit Testing

## Project Features
- Server hostname and operating system identification.
- Disk usage and storage monitoring.
- System health information collection.
- Linux server health-check automation.
- Windows server health-check automation.
- JSON-based health report generation.
- Automated testing using Python unittest.
- Continuous Integration using GitHub Actions.

## Project Structure

```text
server-monitoring-automation/
├── monitoring/
│   └── monitor.py
├── scripts/
│   ├── linux_health_check.sh
│   └── windows_health_check.ps1
├── tests/
│   └── test_monitor.py
├── reports/
├── .github/
│   └── workflows/
│       └── ci.yml
└── requirements.txt
```

## How to Run

### Python Monitoring
```bash
python monitoring/monitor.py
```

### Linux Health Check
```bash
bash scripts/linux_health_check.sh
```

### Windows Health Check
```powershell
.\scripts\windows_health_check.ps1
```

### Run Automated Tests
```bash
python -m unittest discover -s tests -v
```

## CI/CD
GitHub Actions automatically executes unit tests, runs Python server monitoring, performs Linux health checks, and uploads the generated JSON report as a workflow artifact.

## Learning Outcomes
- Server health monitoring fundamentals.
- Linux and Windows system information collection.
- Python automation and scripting.
- Automated testing and CI workflows.
- Technical documentation and reporting.

## Author
Priyanka Erla

GitHub: https://github.com/priyanka57161-gif
