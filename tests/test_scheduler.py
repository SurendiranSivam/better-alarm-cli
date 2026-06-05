import pytest
from datetime import datetime, timedelta
from better_alarm.storage import JsonStorage
from better_alarm.service import AlarmService
from better_alarm.scheduler import Scheduler
from better_alarm.models import Alarm

def test_scheduler_trigger(tmp_path):
    storage = JsonStorage(filepath=str(tmp_path / "alarms.json"))
    service = AlarmService(storage)
    
    # Create an alarm in the past
    past_time = datetime.now() - timedelta(minutes=5)
    alarm = Alarm(time=past_time, category="Test")
    storage.save_alarms([alarm])
    
    scheduler = Scheduler(service)
    # Call _check_alarms directly instead of starting thread to avoid race conditions
    scheduler._check_alarms()
    
    loaded = storage.load_alarms()
    assert loaded[0].triggered is True
    assert loaded[0].enabled is False

def test_scheduler_disabled_alarm(tmp_path):
    storage = JsonStorage(filepath=str(tmp_path / "alarms.json"))
    service = AlarmService(storage)
    
    # Create an alarm in the past, but disabled
    past_time = datetime.now() - timedelta(minutes=5)
    alarm = Alarm(time=past_time, category="Test", enabled=False)
    storage.save_alarms([alarm])
    
    scheduler = Scheduler(service)
    scheduler._check_alarms()
    
    loaded = storage.load_alarms()
    assert loaded[0].triggered is False

def test_scheduler_lifecycle(tmp_path):
    storage = JsonStorage(filepath=str(tmp_path / "alarms.json"))
    service = AlarmService(storage)
    
    scheduler = Scheduler(service, poll_interval=1)
    scheduler.start()
    assert scheduler._running is True
    assert scheduler._thread.is_alive() is True
    
    scheduler.stop()
    assert scheduler._running is False
    assert scheduler._thread.is_alive() is False
