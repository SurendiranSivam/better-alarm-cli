from dataclasses import dataclass, field
from datetime import datetime
import uuid
from typing import Optional

@dataclass
class Alarm:
    time: datetime
    category: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    enabled: bool = True
    triggered: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    snooze_count: int = 0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "time": self.time.isoformat(),
            "category": self.category,
            "enabled": self.enabled,
            "triggered": self.triggered,
            "created_at": self.created_at.isoformat(),
            "snooze_count": self.snooze_count,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Alarm":
        return cls(
            id=data["id"],
            time=datetime.fromisoformat(data["time"]),
            category=data.get("category", "General"),
            enabled=data.get("enabled", True),
            triggered=data.get("triggered", False),
            created_at=datetime.fromisoformat(data["created_at"]),
            snooze_count=data.get("snooze_count", 0),
        )
