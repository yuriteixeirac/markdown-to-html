from src.enums import State
from src.enums.state import State


def test_check_state():
    assert State.check_state('## HEADER') == State.HEADER
    assert State.check_state('- LIST ITEM') == State.LIST
    assert State.check_state('``` CODE BLOCK ```') == State.CODE
