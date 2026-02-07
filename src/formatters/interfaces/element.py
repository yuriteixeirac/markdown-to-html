from abc import ABC, abstractmethod


class Element(ABC):
    def __init__(self, content: str):
        self.content = self._turn_into_html(content)
    

    @abstractmethod
    def _turn_into_html(line: str) -> None:
        pass


    def __str__(self) -> str:
        return self.content
