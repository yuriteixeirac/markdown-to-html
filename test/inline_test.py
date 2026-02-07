from formatters.inlines import Anchor, Bold, Italic


def test_anchor():
    assert Anchor.convert('[License](#license)') == '<a href="#license">License</a>'
    assert Anchor.convert('[Google](https://www.google.com)') == '<a href="https://www.google.com">Google</a>'


def test_bold():
    assert Bold.convert('This is **IMPORTANT**') == 'This is <strong>IMPORTANT</strong>'
    assert Bold.convert('This is *ITALIC*') == 'This is *ITALIC*' # No bolding


def test_italic():
    assert Italic.convert('This is ACTUAL *italic*') == 'This is ACTUAL <em>italic</em>'
    assert Italic.convert('This is **bold**, not italic') == 'This is **bold**, not italic'
