import json
import os
from pathlib import Path
from typing import List, Optional
from .models import Alarm
import logging

logger = logging.getLogger(__name__)

class Storage:
    def load_alarms(self) -> List[Alarm]:
        raise NotImplementedError

    def save_alarms(self, alarms: List[Alarm]) -> None:
        raise NotImplementedError

class JsonStorage(Storage):
    def __init__(self, filepath: Optional[str] = None):
        if filepath:
            self.filepath = Path(filepath)
        else:
            self.filepath = Path.home() / ".better_alarm" / "alarms.json"
        
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

    def load_alarms(self) -> List[Alarm]:
        if not self.filepath.exists():
            return []
        
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
                return [Alarm.from_dict(item) for item in data]
        except json.JSONDecodeError:
            logger.error(f"Failed to decode JSON from {self.filepath}. Checking for backup.")
            backup_path = self.filepath.with_suffix(".json.bak")
            if backup_path.exists():
                try:
                    with open(backup_path, "r") as f:
                        data = json.load(f)
                        return [Alarm.from_dict(item) for item in data]
                except Exception as e:
                    logger.error(f"Failed to load backup: {e}")
            return []
        except Exception as e:
            logger.error(f"Error loading alarms: {e}")
            return []

    def save_alarms(self, alarms: List[Alarm]) -> None:
        if self.filepath.exists():
            backup_path = self.filepath.with_suffix(".json.bak")
            try:
                import shutil
                shutil.copy2(self.filepath, backup_path)
            except Exception as e:
                logger.warning(f"Could not create backup: {e}")

        data = [alarm.to_dict() for alarm in alarms]
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)
