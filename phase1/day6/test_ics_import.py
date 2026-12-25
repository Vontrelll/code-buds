from ics_import import merge_calendars, read_ics, conflict_check, filter_dates, convert_to_json, main, Event
from pathlib import Path
import pytest, json 
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
TEAMS = HERE / "teams.ics"
FAMILY = HERE / "family.ics"


@pytest.fixture
def repeat_ics():
    file = HERE / "repeats.ics"
    call = read_ics(file)
    return call


@pytest.fixture
def zones_ics():
    file = HERE / "zones.ics"
    call = read_ics(file)
    return call


@pytest.fixture
def real_events():
    file = HERE / "real.ics"
    call = read_ics(file)
    return call


@pytest.fixture
def teams_ics():
    file = HERE / "teams.ics"
    call = read_ics(file)
    return call


@pytest.fixture
def merge_paths():
    teams = HERE / "teams.ics"
    family = HERE / "family.ics"
    nonexistent = HERE / "nonexistent.ics"
    call = merge_calendars([teams, family, nonexistent])
    return call


def test_maya_basketball(teams_ics):
    maya = [e for e in teams_ics if e.summary == "Maya basketball"]
    assert len(maya) == 6
    assert [e.start.date() for e in maya] == [
        date(2027, 3, 8),
        date(2027, 3, 10),
        date(2027, 3, 15),
        date(2027, 3, 17),
        date(2027, 3, 22),
        date(2027, 3, 24),
    ]
    assert all(e.start.hour == 17 and e.start.minute == 0 for e in maya)
    assert maya[0].start.utcoffset() == timedelta(hours=-6)
    assert maya[-1].start.utcoffset() == timedelta(hours=-5)


def test_leo_swim_until(teams_ics):
    leo = [e for e in teams_ics if e.summary == "Leo swim lessons"]
    assert [e.start.date() for e in leo] == [
        date(2027, 3, 2),
        date(2027, 3, 4),
        date(2027, 3, 9),
        date(2027, 3, 11),
    ]


def test_maya_youth_league(teams_ics):
    league = [e for e in teams_ics if e.summary == "Maya youth league"]
    dates = [e.start.date() for e in league]
    assert dates == [
        date(2027, 3, 6),
        date(2027, 3, 7),
        date(2027, 3, 20),
        date(2027, 4, 3),
    ]
    assert date(2027, 3, 21) not in dates
    assert not any(date(2027, 3, 8) <= d <= date(2027, 3, 14) for d in dates)


def test_ava_dance(teams_ics):
    ava = [e for e in teams_ics if e.summary == "Ava dance"]
    dates = [e.start.date() for e in ava]
    assert len(ava) == 8
    assert ava[0].start.weekday() == 4
    assert date(2027, 3, 1) not in dates
    assert dates == [
        date(2027, 3, 5),
        date(2027, 3, 8),
        date(2027, 3, 12),
        date(2027, 3, 15),
        date(2027, 3, 19),
        date(2027, 3, 22),
        date(2027, 3, 26),
        date(2027, 3, 29),
    ]


def test_len_merge(merge_paths):
    assert len(merge_paths) == 33
    teams = [e for e in merge_paths if e.calendar == "teams"]
    family = [e for e in merge_paths if e.calendar == "family"]
    assert len(teams) == 27
    assert len(family) == 6
    assert all(e.calendar in ("teams", "family") for e in merge_paths)


def test_conflicts(merge_paths):
    conflicts = conflict_check(merge_paths)
    assert len(conflicts) == 7
    assert all(a.summary != "Pizza night" and b.summary != "Pizza night" for a, b in conflicts)
    assert all(not a.all_day and not b.all_day for a, b in conflicts)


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
    file = HERE / "sample.ics"
    call = read_ics(file)
    assert 3 == len(call), "The length of call should be 3 items"


def test_summary():
    file = HERE / "sample.ics"
    call = read_ics(file)
    assert call[0].summary == "Maya soccer practice"
    assert call[0].all_day == False


def test_all_day():
    file = HERE / "sample.ics"
    call = read_ics(file)
    assert call[2].all_day == True, "This event's all day should be True"


def test_zones_len(zones_ics):
    assert len(zones_ics) == 6, "Length should be 6."


def test_order(zones_ics):
    assert [e.summary for e in zones_ics] == [
        "Maya soccer practice",
        "Grandma lands at O'Hare",
        "Leo piano lesson with Ms. Grant at the downtown music school on Oak Street",
        "No school",
        "Leo ski trip check-in",
        "Ava basketball game",
    ], "Should be ordered: Maya soccer, Grandma lands, Leo, No School, Leo ski trip, Ava basketball"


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
    winter_list = []
    for event in repeat_ics:
        if event.summary == "Winter break":
            winter_list.append(event)
    assert len(winter_list) == 2
    for event in winter_list:
        assert type(event.start) is date


def test_ava_swim_team(repeat_ics):
    ava_list = []
    for event in repeat_ics:
        if event.summary == "Ava swim team":
            ava_list.append(event)
    assert len(ava_list) == 4
    assert ava_list[2].start.date() == date(2027, 3, 16)
    assert ava_list[2].start.hour == 18

def test_filter_dates_week_range():
    events = merge_calendars([TEAMS, FAMILY])
    filtered = filter_dates(events, date(2027, 3, 8), date(2027, 3, 14))
    conflicts = conflict_check(filtered)
    assert len(filtered) == 10
    assert len(conflicts) == 3


def test_filter_dates_single_day():
    events = merge_calendars([TEAMS, FAMILY])
    filtered = filter_dates(events, date(2027, 3, 16), date(2027, 3, 16))
    assert len(filtered) == 2
    assert {e.summary for e in filtered} == {"Spring break", "Grandma video call"}


def test_filter_dates_late_night_utc_uses_chicago_date():
    late_utc = Event(
        summary="Late UTC Call",
        start=datetime(2027, 3, 17, 1, 30, tzinfo=ZoneInfo("UTC")),
        end=datetime(2027, 3, 17, 2, 0, tzinfo=ZoneInfo("UTC")),
        all_day=False,
        tzid=None,
        calendar="family",
    )
    assert len(filter_dates([late_utc], date(2027, 3, 16), date(2027, 3, 16))) == 1
    assert len(filter_dates([late_utc], date(2027, 3, 17), date(2027, 3, 17))) == 0


def test_filter_dates_open_ended():
    events = merge_calendars([TEAMS, FAMILY])
    assert len(filter_dates(events, date(2027, 3, 20), None)) == 8
    assert len(filter_dates(events, None, date(2027, 3, 7))) == 5
    assert len(filter_dates(events, None, None)) == 33


def test_convert_to_json_format():
    events = merge_calendars([TEAMS, FAMILY])
    filtered = filter_dates(events, date(2027, 3, 16), date(2027, 3, 16))
    conflicts = conflict_check(filtered)
    data = json.loads(convert_to_json(filtered, conflicts))
    assert data["event_count"] == 2
    assert data["conflict_count"] == 0
    assert data["events"][0]["start"] == "2027-03-16"
    assert data["events"][1]["start"] == "2027-03-16T18:00:00-05:00"


def test_cli_conflicts_only(capsys):
    code = main([str(TEAMS), str(FAMILY), "--from", "2027-03-08", "--to", "2027-03-14", "--conflicts-only"])
    captured = capsys.readouterr()
    assert code == 0
    assert captured.err == ""
    assert "Grandpa birthday" not in captured.out
    assert "Ava dance" in captured.out
    assert "Leo dentist" in captured.out


def test_cli_json_output(capsys):
    code = main([str(TEAMS), str(FAMILY), "--from", "2027-03-16", "--to", "2027-03-16", "--json"])
    captured = capsys.readouterr()
    assert code == 0
    assert captured.err == ""
    data = json.loads(captured.out)
    assert data["event_count"] == 2
    assert data["conflict_count"] == 0


def test_cli_errors_write_to_stderr(capsys):
    code = main([str(TEAMS), "--from", "bad-date"])
    captured = capsys.readouterr()
    assert code != 0
    assert captured.out == ""
    assert captured.err != ""

    code = main([str(TEAMS), "--from", "2027-03-20", "--to", "2027-03-08"])
    captured = capsys.readouterr()
    assert code != 0
    assert captured.out == ""
    assert captured.err != ""

    code = main([str(HERE / "does_not_exist.ics")])
    captured = capsys.readouterr()
    assert code != 0
    assert captured.out == ""
    assert captured.err != ""
