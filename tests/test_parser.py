from datetime import datetime, timedelta
from better_alarm.parser import parse_time

def test_parse_in_15_minutes():
    parsed = parse_time("in 15 minutes")
    assert parsed is not None
    delta = parsed - datetime.now()
    assert 14 <= delta.total_seconds() / 60 <= 16

def test_parse_invalid():
    parsed = parse_time("when I feel like it")
    assert parsed is None
