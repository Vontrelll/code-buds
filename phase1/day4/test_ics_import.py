from ics_import import read_ics
from pathlib import Path
import pytest 
from datetime import date, datetime
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent

@pytest.fixture
def repeat_ics():
    file = HERE/"repeats.ics"
    call = read_ics(file)
    return call

@pytest.fixture
def zones_ics():
    file = HERE/"zones.ics"
    call = read_ics(file)
    return call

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

def test_zones_len(zones_ics):
    assert len(zones_ics) == 6, "Length should be 6."


def test_order(zones_ics):
    assert [e.summary for e in zones_ics] == ["Maya soccer practice",
"Grandma lands at O'Hare",
"Leo piano lesson with Ms. Grant at the downtown music school on Oak Street",
"No school",
"Leo ski trip check-in",
"Ava basketball game",], "Should be ordered: Maya soccer, Grandma lands, Leo, No School, Leo ski trip, Ava basketball"

def test_maya_start(zones_ics):
    assert zones_ics[0].start == datetime(2026, 12, 15, 16, 0, tzinfo=ZoneInfo("America/Chicago")), "Maya start should be December 15, 2026, 4:00 PM in Chicago"

def test_grandma_aware_time(zones_ics):
    assert zones_ics[1].start.tzinfo is not None
    assert zones_ics[1].start == datetime(2026, 12, 15, 16, 30, tzinfo=ZoneInfo("America/Chicago"))

def test_no_school(zones_ics):
    assert zones_ics[3].start == datetime(2026, 12, 18).date()
    assert not isinstance(zones_ics[3].start, datetime)

def test_len_of_repeat(repeat_ics):
    assert len(repeat_ics) == 20, "length should be 20"

def test_summary_order(repeat_ics):

    assert repeat_ics[1].summary == "Leo piano lesson", "Leo should be the second item"

def test_maya_appeareance(repeat_ics):
    maya_list = []

    for event in repeat_ics:
        if not event.summary == "Maya soccer practice":
             continue 
        
        maya_list.append(event)

    for event in maya_list:
        assert event.start.date() != date(2026, 12, 22)
    
    assert len(maya_list) == 3, "Maya should show 3 times"

def test_winter_break(repeat_ics):
    winter_list=[]
    for event in repeat_ics:
        if event.summary == "Winter break":
            winter_list.append(event)
    assert len(winter_list) == 2
    for event in winter_list:
        assert type(event.start) is date

def test_ava_swim_team(repeat_ics):
    ava_list= []
    for event in repeat_ics:
        if event.summary == "Ava swim team":
            ava_list.append(event)

    assert len(ava_list) == 4
    assert ava_list[2].start.date() == date(2027, 3, 16)
    assert ava_list[2].start.hour == 18
    
        


