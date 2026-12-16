from ics_import import read_ics
from pathlib import Path

HERE = Path(__file__).parent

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
