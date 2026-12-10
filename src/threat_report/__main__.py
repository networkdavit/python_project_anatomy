"""Точка входа: собрать события, проанализировать, отправить сводку в API."""

from threat_report import settings
from threat_report.analyzer import find_suspicious
from threat_report.collector import load_events
from threat_report.report import send


def main() -> int:
    config = settings.load_config()
    events = load_events(config["sources"][0]["path"])
    suspicious = find_suspicious(events, config["thresholds"]["failed_logins"])
    code = send(suspicious, settings.API_URL, settings.API_TOKEN)
    print(f"Events sent: {len(suspicious)}, API response: {code}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
