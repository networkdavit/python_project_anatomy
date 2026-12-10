from threat_report.analyzer import find_suspicious


def test_skips_successful_events():
    events = [{"status": "success", "attempts": 1}]
    assert find_suspicious(events, max_attempts=5) == []


def test_catches_failed_over_threshold():
    events = [{"status": "failed", "attempts": 7}]
    result = find_suspicious(events, max_attempts=5)
    assert result == [{"status": "failed", "attempts": 7}]


def test_threshold_is_strict():
    # ровно max_attempts не считается подозрительным
    events = [{"status": "failed", "attempts": 5}]
    assert find_suspicious(events, max_attempts=5) == []


def test_default_threshold_is_five():
    events = [{"status": "failed", "attempts": 6}]
    assert len(find_suspicious(events)) == 1
