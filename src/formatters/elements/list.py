from ..interfaces.element import Element


class List(Element):
    def _turn_into_html(self, line):
        return f'<li>{line[2:]}</li>'
