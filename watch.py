import csv
import json
import time
from pathlib import Path
from monitor import check_service, save_result

BASE_DIR = Path(__file__).resolve().parent


def save_incident(result, previous_status):
    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(exist_ok=True)

    incident = {
        "timestamp": result["timestamp"],
        "service": result["service"],
        "previous_status": previous_status,
        "new_status": result["status"]
    }

    with (log_dir / "incidents.csv").open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=incident.keys())

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(incident)


def main():
    config = json.loads(
        (BASE_DIR / "config.json").read_text(encoding="utf-8")
    )

    previous = {}

    print("Monitoring started. Press Ctrl+C to stop.")

    try:
        while True:
            for service in config["services"]:
                result = check_service(service)
                save_result(result)

                name = result["service"]
                status = result["status"]

                if name in previous and previous[name] != status:
                    save_incident(result, previous[name])
                    print(f"[ALERT] {name}: {previous[name]} -> {status}")

                previous[name] = status

                print(f"{name} | {status} | {result['latency_ms']} ms")

            time.sleep(5)

    except KeyboardInterrupt:
        print("Monitoring stopped.")


if __name__ == "__main__":
    main()
