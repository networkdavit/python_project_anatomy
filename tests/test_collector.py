from threat_report.collector import load_events


def test_load_events_reads_csv(tmp_path):
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(
        "timestamp,user,status,attempts\n"
        "2026-12-01T09:12:00,alice,success,1\n"
        "2026-12-01T09:25:15,bob,failed,7\n",
        encoding="utf-8",
    )
    events = load_events(csv_file)
    assert len(events) == 2
    assert events[0]["user"] == "alice"
    assert events[1]["attempts"] == "7"  # CSV читается как строки


def test_load_events_empty_file(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("timestamp,user,status,attempts\n", encoding="utf-8")
    assert load_events(csv_file) == []
