from dataclasses import dataclass
from pathlib import Path
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo

@dataclass
class Event:
    summary: str
    start: datetime|date
    end: datetime|date
    all_day: bool 
    tzid: str | None = None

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
                    date_only = False
                    event_timezone = None

                if line == "END:VEVENT":
                    inside = False
                    summary = event_dict.get("SUMMARY")
                    start = event_dict.get("DTSTART")
                    end = event_dict.get("DTEND")
                    event = Event(summary, start, end, all_day=date_only, tzid=event_timezone)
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

    except FileNotFoundError:
        print(f"This file {path} was not found.")

    return sorted(list_of_events, key=sorted_time)

def sorted_time(event):
    if event.all_day == True:
       return datetime(event.start.year, event.start.month, event.start.day, tzinfo=ZoneInfo("America/Chicago"))
    
    else:
       return event.start


def main():
    file = ics_file
    call = read_ics(file)
    for event in call:
        if event.all_day:
            print(f"{event.summary} {event.start} All Day")
        
        else: 
            print(event.summary, event.start.astimezone(ZoneInfo("America/Chicago")))


if __name__ == "__main__":
    main()


