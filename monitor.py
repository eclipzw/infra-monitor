import csv
import json
import socket
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def check_service(service):
    start = time.perf_counter()
    status = "DOWN"

    try:
        if service["type"] == "http":
            with urllib.request.urlopen(service["url"], timeout=3) as response:
                status = "UP"
                detail = f"HTTP {response.status}"

        elif service["type"] == "tcp":
            with socket.create_connection(
                (service["host"], service["port"]), timeout=3
            ):
                status = "UP"
                detail = f"TCP {service['port']}"
        else:
            detail = "Unsupported service type"

    except (OSError, urllib.error.URLError):
        detail = "Service unavailable"

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": service["name"],
        "type": service["type"],
        "status": status,
        "latency_ms": round((time.perf_counter() - start) * 1000, 2),
        "detail": detail
    }


def save_result(result):
    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(exist_ok=True)
    file_path = log_dir / "checks.csv"

    with file_path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=result.keys())

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(result)


def main():
    config = json.loads(
        (BASE_DIR / "config.json").read_text(encoding="utf-8")
    )

    for service in config["services"]:
        result = check_service(service)
        save_result(result)

        print(
            f"{result['service']} | {result['status']} | "
            f"{result['latency_ms']} ms"
        )


if __name__ == "__main__":
    main()
