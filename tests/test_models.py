from datetime import datetime
from better_alarm.models import Alarm

def test_alarm_creation():
    now = datetime.now()
    alarm = Alarm(time=now, category="Workout")
    assert alarm.category == "Workout"
    assert alarm.enabled is True
    assert alarm.triggered is False
    assert alarm.snooze_count == 0

def test_alarm_serialization():
    now = datetime.now()
    alarm = Alarm(time=now, category="Meeting")
    data = alarm.to_dict()
    
    assert data["category"] == "Meeting"
    assert data["enabled"] is True
    
    restored = Alarm.from_dict(data)
    assert restored.id == alarm.id
    assert restored.category == alarm.category
