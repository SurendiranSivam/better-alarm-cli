import pytest
from pathlib import Path
from datetime import datetime
from better_alarm.models import Alarm
from better_alarm.storage import JsonStorage
import json

@pytest.fixture
def temp_storage(tmp_path):
    filepath = tmp_path / "alarms.json"
    return JsonStorage(filepath=str(filepath))

def test_save_and_load_alarms(temp_storage):
    alarms = [Alarm(time=datetime.now(), category="Test")]
    temp_storage.save_alarms(alarms)
    
    loaded = temp_storage.load_alarms()
    assert len(loaded) == 1
    assert loaded[0].category == "Test"

def test_load_empty(temp_storage):
    loaded = temp_storage.load_alarms()
    assert len(loaded) == 0

def test_corrupted_json_recovery(temp_storage):
    # Write valid data first
    alarms = [Alarm(time=datetime.now(), category="Backup Test")]
    temp_storage.save_alarms(alarms)
    
    # Save a second time so the previous valid state is backed up
    temp_storage.save_alarms(alarms)
    
    # Simulate corruption of the main file
    with open(temp_storage.filepath, "w") as f:
        f.write("{invalid json]")
        
    # Should recover from backup
    loaded = temp_storage.load_alarms()
    assert len(loaded) == 1
    assert loaded[0].category == "Backup Test"
