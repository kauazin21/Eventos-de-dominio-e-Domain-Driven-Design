# events/domain_event.py
from dataclasses import dataclass, field
from datetime import datetime
import uuid

@dataclass(frozen=True, kw_only=True)
class DomainEvent:
    event_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    occurred_on: datetime = field(default_factory=datetime.utcnow)

    def __str__(self) -> str:
        return f"[{self.__class__.__name__}] id={self.event_id} at={self.occurred_on.isoformat()}"
