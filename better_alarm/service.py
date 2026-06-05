from typing import List, Optional
from datetime import datetime, timedelta
import logging
from .models import Alarm
from .storage import Storage
from .parser import parse_time

logger = logging.getLogger(__name__)

class AlarmService:
    def __init__(self, storage: Storage):
        self.storage = storage

    def add_alarm(self, time_str: str, category: str = "General") -> Optional[Alarm]:
        parsed_time = parse_time(time_str)
        if not parsed_time:
            logger.error(f"Failed to parse time string: {time_str}")
            return None

        alarm = Alarm(time=parsed_time, category=category)
        alarms = self.storage.load_alarms()
        alarms.append(alarm)
        self.storage.save_alarms(alarms)
        return alarm

    def list_alarms(self) -> List[Alarm]:
        return self.storage.load_alarms()

    def get_alarm(self, alarm_id: str) -> Optional[Alarm]:
        alarms = self.storage.load_alarms()
        for alarm in alarms:
            if alarm.id == alarm_id or alarm.id.startswith(alarm_id):
                return alarm
        return None

    def delete_alarm(self, alarm_id: str) -> bool:
        alarms = self.storage.load_alarms()
        initial_len = len(alarms)
        alarms = [a for a in alarms if not (a.id == alarm_id or a.id.startswith(alarm_id))]
        if len(alarms) < initial_len:
            self.storage.save_alarms(alarms)
            return True
        return False

    def toggle_alarm(self, alarm_id: str, enabled: bool) -> bool:
        alarms = self.storage.load_alarms()
        for alarm in alarms:
            if alarm.id == alarm_id or alarm.id.startswith(alarm_id):
                alarm.enabled = enabled
                self.storage.save_alarms(alarms)
                return True
        return False

    def snooze_alarm(self, alarm_id: str, minutes: int = 5) -> Optional[Alarm]:
        alarms = self.storage.load_alarms()
        for alarm in alarms:
            if alarm.id == alarm_id or alarm.id.startswith(alarm_id):
                alarm.time = datetime.now() + timedelta(minutes=minutes)
                alarm.triggered = False
                alarm.enabled = True
                alarm.snooze_count += 1
                self.storage.save_alarms(alarms)
                return alarm
        return None
