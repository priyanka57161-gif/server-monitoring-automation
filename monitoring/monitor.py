
import platform
import shutil
import json
import os
from datetime import datetime


def get_server_health():
    """Collect basic server health information."""

    disk = shutil.disk_usage(os.getcwd())

    health = {
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "disk_total_gb": round(disk.total / (1024 ** 3), 2),
        "disk_used_gb": round(disk.used / (1024 ** 3), 2),
        "disk_free_gb": round(disk.free / (1024 ** 3), 2),
        "disk_usage_percent": round(
            (disk.used / disk.total) * 100, 2
        ),
        "timestamp": datetime.now().isoformat()
    }

    return health


def save_report(data, filename="server_health_report.json"):
    """Save health information as JSON."""

    os.makedirs("reports", exist_ok=True)

    with open(os.path.join("reports", filename), "w") as file:
        json.dump(data, file, indent=4)


def main():
    health = get_server_health()

    print("===== SERVER HEALTH REPORT =====")

    for key, value in health.items():
        print(f"{key}: {value}")

    save_report(health)

    print("\nHealth report generated successfully.")


if __name__ == "__main__":
    main()
  
