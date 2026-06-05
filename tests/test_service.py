import pytest
from better_alarm.storage import JsonStorage
from better_alarm.service import AlarmService

@pytest.fixture
def service(tmp_path):
    storage = JsonStorage(filepath=str(tmp_path / "alarms.json"))
    return AlarmService(storage)

def test_add_alarm(service):
    alarm = service.add_alarm("in 10 minutes", "Meeting")
    assert alarm is not None
    assert alarm.category == "Meeting"
    assert len(service.list_alarms()) == 1

def test_add_alarm_invalid_time(service):
    alarm = service.add_alarm("invalid time")
    assert alarm is None
    assert len(service.list_alarms()) == 0

def test_toggle_alarm(service):
    alarm = service.add_alarm("in 10 minutes", "Test")
    assert alarm.enabled is True
    
    success = service.toggle_alarm(alarm.id, False)
    assert success is True
    
    updated = service.get_alarm(alarm.id)
    assert updated.enabled is False

def test_delete_alarm(service):
    alarm = service.add_alarm("in 10 minutes", "Test")
    assert len(service.list_alarms()) == 1
    
    success = service.delete_alarm(alarm.id)
    assert success is True
    assert len(service.list_alarms()) == 0

def test_snooze_alarm(service):
    alarm = service.add_alarm("in 10 minutes", "Test")
    snoozed = service.snooze_alarm(alarm.id, minutes=10)
    
    assert snoozed is not None
    assert snoozed.snooze_count == 1
