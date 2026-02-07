import re
from formatters.interfaces.inline import Inline


class Anchor(Inline):
    PATTERN = r'(\[.*\])(\(.*\))'

    @staticmethod
    def convert(line: str) -> str:
        match = re.search(Anchor.PATTERN, line)
        if match is None:
            return line
        content = match.groups()
        for i in range(0, len(content), 2):
            line = line.replace(f'{content[i]}{content[i+1]}', f'<a href="{content[i+1][1:-1]}">{content[i][1:-1]}</a>')
        return line
