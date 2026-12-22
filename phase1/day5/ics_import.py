from dataclasses import dataclass, replace
from pathlib import Path
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo

DAY_NUMBERS = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}

@dataclass
class Event:
    summary: str
    start: datetime|date
    end: datetime|date
    all_day: bool 
    tzid: str | None = None
    calendar: str | None = None

HERE = Path(__file__).parent
ics_file = HERE/"zones.ics"


def read_ics(path):
    inside = False
    list_of_events = []
    joined = []
    
    try:
        with open(path) as f:
            for line in f:
                new_line = line.rstrip("\n")

                if not joined:
                    joined.append(new_line)

                elif new_line.startswith(" ") or new_line.startswith("\t"):
                    joined[-1] = joined[-1] + new_line[1:]
                
                else:
                    joined.append(new_line)

            for raw in joined: 
                line = raw.strip()

                if not line:
                    continue 
                if ":" not in line:
                    continue 

                name, raw_value = line.split(":", 1)

                        # DTSTART;TZID=America/Chicago;VALUE=DATE-TIME:20261219T100000
                parts = name.split(";")
                param_dictionary = {}

                for section in parts[1:]:
                    parameter, param_value = section.split("=", 1)
                    param_dictionary[parameter] = param_value

                if line == "BEGIN:VEVENT": 
                    inside = True
                    event_dict = {}
                    rrule_dict = {}
                    exdate_list = []
                    date_only = False
                    event_timezone = None


                if line == "END:VEVENT":
                    inside = False
                    summary = event_dict.get("SUMMARY")
                    start = event_dict.get("DTSTART")
                    end = event_dict.get("DTEND")
                    event = Event(summary, start, end, all_day=date_only, tzid=event_timezone)

                    if rrule_dict:
                         repeat_event = repeating_events(event, rrule_dict, exdate_list)
                         for event in repeat_event:
                            list_of_events.append(event)
            
                    else:    
                      list_of_events.append(event)
            

                elif inside:
                    if line.startswith("UID:"):
                        continue  

                    if parts[0] == "DTSTART" or parts[0] == "DTEND":
                        if param_dictionary.get("VALUE") == "DATE":
                         date_only = True
                         
                         date = datetime.strptime(raw_value, "%Y%m%d").date()

                         event_dict[parts[0]] = date

                        if "TZID" in param_dictionary:
                            event_timezone= param_dictionary["TZID"]
                    

                    if (parts[0] == "DTSTART" or parts[0] == "DTEND") and "TZID" in param_dictionary:
                        tz_naive_time = datetime.strptime(raw_value, "%Y%m%dT%H%M%S")
                        tz_converted_time = tz_naive_time.replace(tzinfo=ZoneInfo(param_dictionary["TZID"]))
                        event_dict[parts[0]] = tz_converted_time

                    if (parts[0] == "DTSTART" or parts[0] == "DTEND") and raw_value.endswith("Z"):
                        naive_utc_time = datetime.strptime(raw_value, "%Y%m%dT%H%M%SZ")
                        utc_converted_time = naive_utc_time.replace(tzinfo=timezone.utc)
                        event_dict[parts[0]] = utc_converted_time

                    if (parts[0] == "DTSTART" or parts[0] == "DTEND") and "TZID" not in param_dictionary and not raw_value.endswith("Z") and param_dictionary.get("VALUE") != "DATE":
                        tz_naive_time = datetime.strptime(raw_value, "%Y%m%dT%H%M%S")
                        tz_chicago_time = tz_naive_time.replace(tzinfo=ZoneInfo("America/Chicago"))

                        event_dict[parts[0]] = tz_chicago_time

                    
                    if parts[0] != "DTSTART" and parts[0] != "DTEND": 
                         event_dict[parts[0]]= raw_value

                    if parts[0] == "RRULE":
                        pairs = raw_value.split(";")
                        for pair in pairs:
                            key, value = pair.split("=")
                            rrule_dict[key] = value


                    
                    if parts[0] == "EXDATE":
                        dates = raw_value.split(",")

                        for date in dates:
                            if date.endswith("Z"):
                                naive_utc_time = datetime.strptime(date, "%Y%m%dT%H%M%SZ")
                                utc_converted_time = naive_utc_time.replace(tzinfo=timezone.utc)
                                exdate_list.append(utc_converted_time)



                            if not date.endswith("Z") and param_dictionary.get("VALUE") != "DATE"  and "TZID" not in param_dictionary :
                                tz_naive_time = datetime.strptime(date, "%Y%m%dT%H%M%S")
                                tz_chicago_time = tz_naive_time.replace(tzinfo=ZoneInfo("America/Chicago"))
                                exdate_list.append(tz_chicago_time)


                            if "TZID" in param_dictionary:
                                tz_naive_time = datetime.strptime(date, "%Y%m%dT%H%M%S")
                                tz_converted_time = tz_naive_time.replace(tzinfo=ZoneInfo(param_dictionary["TZID"]))
                                exdate_list.append(tz_converted_time)

                            if param_dictionary.get("VALUE") == "DATE":
                                 date = datetime.strptime(date, "%Y%m%d").date()
                                 exdate_list.append(date)



    except FileNotFoundError:
        print(f"This file {path} was not found.")

    return sorted(list_of_events, key=sorted_time)

def sorted_time(event):
    if event.all_day == True:
       return datetime(event.start.year, event.start.month, event.start.day, tzinfo=ZoneInfo("America/Chicago"))
    
    else:
       return event.start


def repeating_events(event, rrule: dict, exdates: list):
    kept = []
    day_to_num = []

    if rrule.get("BYDAY"):
        days = rrule["BYDAY"].split(",")
        for day in days:
            if day in DAY_NUMBERS:
                day_to_num.append(DAY_NUMBERS[day])
        day_to_num.sort()
    else:
        no_byday = event.start.weekday()
        day_to_num.append(no_byday)

    if not rrule.get("INTERVAL"):
        frequency = timedelta(weeks=1)
    else:
        Interval_count = int(rrule.get("INTERVAL"))
        frequency = timedelta(weeks=Interval_count)

    current = event.start
    monday = current - timedelta(days=current.weekday())
    duration = event.end - event.start if event.end is not None else None

    if rrule.get("COUNT"):
        count = 0
        occurences = int(rrule["COUNT"])

        while True:
            for day in day_to_num:
                next = monday + timedelta(days=day)

                if next < current:
                    continue

                if count >= occurences:
                    return kept

                count += 1

                if next in exdates:
                    continue

                new_end = next + duration if duration is not None else None
                new_event = replace(event, start=next, end=new_end)
                kept.append(new_event)

            monday += frequency

    elif rrule.get("UNTIL"):
        until_time = rrule["UNTIL"]
        until_naive_time = datetime.strptime(until_time, "%Y%m%dT%H%M%SZ")
        utc_converted_time = until_naive_time.replace(tzinfo=timezone.utc)

        while True:
            for day in day_to_num:
                next = monday + timedelta(days=day)

                if next < current:
                    continue

                if isinstance(next, datetime):
                    if next > utc_converted_time:
                        return kept
                else:
                    if next > utc_converted_time.date():
                        return kept

                if next in exdates:
                    continue

                new_end = next + duration if duration is not None else None
                new_event = replace(event, start=next, end=new_end)
                kept.append(new_event)

            monday += frequency

    else:
        count = 0
        occurences = 8

        while True:
            for day in day_to_num:
                next = monday + timedelta(days=day)

                if next < current:
                    continue

                if count >= occurences:
                    return kept

                count += 1

                if next in exdates:
                    continue

                new_end = next + duration if duration is not None else None
                new_event = replace(event, start=next, end=new_end)
                kept.append(new_event)

            monday += frequency

def merge_calendars(files: list) -> list[Event]:
    combined_list= []
    
    for file in files:
        name = Path(file).stem
        read_file = read_ics(file)
        for event in read_file:
            combined_list.append(replace(event, calendar=name))
        
    return sorted(combined_list, key=sorted_time)


def conflict_check(events: list) -> list[tuple]:
    conflict_pairs = []

    for i, event in enumerate(events):

        for second in events[i+1:]:
            if event.all_day or second.all_day:
                continue 

            if event.start < second.end and second.start < event.end:
                conflict_pairs.append((event, second))
            

    return conflict_pairs
















        

def main():
    team_file = HERE/"teams.ics"
    family_file = HERE/"family.ics"


    call = merge_calendars([team_file, family_file])
    print(len(call))

    for event in call:
        print(f"{event.summary} {event.calendar}")
    
    call_two = conflict_check(call)

    print(len(call_two))

    for conflict in call_two:
        event_one, event_two= conflict
        print(event_one.summary, event_two.summary)


if __name__ == "__main__":
    main()


