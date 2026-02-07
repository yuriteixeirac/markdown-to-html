import re
from formatters.interfaces.inline import Inline


class Italic(Inline):
    PATTERN = r'(\*.*?\*)'


    @staticmethod
    def convert(line: str) -> str:
        result = re.findall(Italic.PATTERN, line)
        if result is None:
            return line
        for italic in result:
            if italic == '**':
                continue
            line = line.replace(italic, f'<em>{italic[1:-1]}</em>')
        return line