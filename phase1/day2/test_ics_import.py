from ics_import import read_ics
from pathlib import Path
import pytest 

HERE = Path(__file__).parent

@pytest.fixture
def real_events():
    file = HERE/"real.ics"
    call = read_ics(file)

    return call


def test_len_event(real_events):

    assert len(real_events) == 4, "The list should total 4."


def test_maya(real_events):
    for event in real_events:
        if event.summary == "Maya soccer practice":
            maya_event = event
            break 
    assert maya_event.tzid == "America/Chicago", "Timezone should read America"
    assert maya_event.all_day == False, "All day should read False."


def test_unfolded(real_events):
    assert real_events[1].summary == "Leo piano lesson with Ms. Grant at the downtown music school on Oak Street", "Should be one string"


def test_third_Event(real_events):
    assert real_events[2].all_day == True





def test_reading():
    file = HERE/"sample.ics"
    call = read_ics(file)
    assert 3 == len(call), "The length of call should be 3 items"




def test_summary():
    file = HERE/"sample.ics"
    call = read_ics(file)
    assert call[0].summary == "Maya soccer practice"
    assert call[0].all_day == False

def test_all_day():
    file = HERE/"sample.ics"
    call = read_ics(file)

    assert call[2].all_day == True, "This event's all day should be True"
