from ..interfaces.element import Element


class Paragraph(Element):
    def _turn_into_html(self, line) -> str | None:
        if line in ('', '\n'):
            return None
        return f'<p>{line}</p>\n'
