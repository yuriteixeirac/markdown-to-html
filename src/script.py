from enums import State
from formatters.elements import Header, List, Paragraph, CodeBlock
from formatters.interfaces import Element
from formatters.inlines import Anchor, Bold, Italic


def inline_format(line: str) -> str:
    line = Anchor.convert(line)
    line = Bold.convert(line)
    line = Italic.convert(line)
    return line


def main(filepath: str) -> None:
    current_state: State | None = None
    last_element: Element | None = None
    final_content: list[str] = []

    with open(filepath, 'r') as file:
        for line in file.readlines():
            current_state = State.check_state(line)

            # Ending list
            if isinstance(last_element, List) and State.check_state(line) != State.LIST:
                final_content.append('</ul>')

            # Verificaation chain
            if current_state == State.HEADER:
                current_element = Header(line)

            elif current_state == State.LIST:
                if not isinstance(last_element, List):
                    final_content.append('<ul>')
                current_element = List(line)

            elif current_state == State.CODE:
                if not isinstance(last_element, CodeBlock):
                    final_content.extend(('<pre>', '<code>'))
                    current_element = CodeBlock(line)
                else:
                    final_content.extend(('</code>', '</pre>'))
                    current_element = ''

            elif current_state == None:
                is_code = isinstance(last_element, CodeBlock)
                current_element = CodeBlock(line) if is_code else Paragraph(line)

            elif line in '\n':
                current_element = ''

            final_content.append(current_element)
            last_element = current_element
    

    with open('data/TEST.html', 'w') as file:
        content = [line.__str__() for line in final_content]
        for line in content:
            if line is None:
                continue
            file.writelines(f'{inline_format(line)}\n')


if __name__ == '__main__':
    main(filepath='data/TEST.md')
