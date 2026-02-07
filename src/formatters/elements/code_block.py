from formatters.interfaces import Element


class CodeBlock(Element):
    def _turn_into_html(self, line: str) -> str:
        return line.replace('```', '')[:-1]
