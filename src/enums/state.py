from __future__ import annotations
from enum import Enum
import re

class State(Enum):
    HEADER = r'^(#{1,6})\s.*'
    CODE = r'`{1,3}'
    LIST = r'^-\s.*'


    @classmethod
    def check_state(cls, line: str) -> State | None:
        for pattern in State:
            match = re.search(pattern.value, line)
            if match is not None:
                return pattern
        return None
