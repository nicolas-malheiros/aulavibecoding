from datetime import datetime, timezone
from src.infrastructure.utils import get_current_utc_time, format_iso_date

def test_get_current_utc_time():
    now = get_current_utc_time()
    assert now.tzinfo == timezone.utc

def test_format_iso_date():
    dt = datetime(2026, 6, 8, 10, 0, 0, tzinfo=timezone.utc)
    assert format_iso_date(dt) == "2026-06-08T10:00:00+00:00"
