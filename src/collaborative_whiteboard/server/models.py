from dataclasses import dataclass
from typing import Any


@dataclass
class Message:
    action: str
    data: dict[str, Any]
