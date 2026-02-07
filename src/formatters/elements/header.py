from formatters.interfaces.element import Element


class Header(Element):
    def _turn_into_html(self, line):
        header_intensity: int = 0
        for character in line:
            if character != '#' or header_intensity == 6:
                break
            header_intensity += 1
        return f'<h{header_intensity}>{line[header_intensity+1:]}</h{header_intensity}>'
