import re
from formatters.interfaces.inline import Inline


class Bold(Inline):
    PATTERN = r'(\*\*.*?\*\*)'


    @staticmethod
    def convert(line: str) -> list[str]:
        result = re.findall(Bold.PATTERN, line)
        if result is None:
            return line
        for bolding in result:
            line = line.replace(bolding, f'<strong>{bolding[2:-2]}</strong>')
        return line
