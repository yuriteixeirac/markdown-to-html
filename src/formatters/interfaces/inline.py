from abc import ABC, abstractmethod


class Inline(ABC):
    @abstractmethod
    def convert(line: str) -> str:
        pass
