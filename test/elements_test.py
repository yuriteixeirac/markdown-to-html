from formatters.elements import Paragraph, Header, List


def test_paragraph():
    assert Paragraph('This is a paragraph').__str__() == '<p>This is a paragraph</p>\n'
    assert Paragraph('This is also a paragraph').__str__() == '<p>This is also a paragraph</p>\n'


def test_header():
    assert Header('## This is a header of importance two').__str__() == '<h2>This is a header of importance two</h2>'
    assert Header('#### This is a header of importance four').__str__() == '<h4>This is a header of importance four</h4>'


def test_list():
    assert List('- Very important item').__str__() == '<li>Very important item</li>'
    assert List('- Second most important item').__str__() == '<li>Second most important item</li>'
