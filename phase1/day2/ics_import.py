from dataclasses import dataclass
from pathlib import Path

@dataclass
class Event:
    summary: str
    start: str
    end: str
    all_day: bool 
    tzid: str | None = None

HERE = Path(__file__).parent
ics_file = HERE/"real.ics"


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

            for raw in joined: # DTSTART;TZID=America/Chicago;VALUE=DATE-TIME:20261219T100000
                line = raw.strip()

                if not line:
                    continue 
                if ":" not in line:
                    continue 

                name, raw_value = line.split(":", 1)

                parts = name.split(";")

                param_dictionary = {}

                for section in parts[1:]:
                    parameter, param_value = section.split("=", 1)
                    param_dictionary[parameter] = param_value

                if line == "BEGIN:VEVENT": 
                    inside = True
                    event_dict = {}
                    date_only = False
                    timezone = None

                if line == "END:VEVENT":
                    inside = False
                    summary = event_dict.get("SUMMARY")
                    start = event_dict.get("DTSTART")
                    end = event_dict.get("DTEND")
                    event = Event(summary, start, end, all_day=date_only, tzid=timezone)
                    list_of_events.append(event)

                elif inside:
                    if line.startswith("UID:"):
                        continue  

                    if parts[0] == "DTSTART":
                        if param_dictionary.get("VALUE") == "DATE":
                         date_only = True

                        if "TZID" in param_dictionary:
                            timezone= param_dictionary["TZID"]
                    
                
                    event_dict[parts[0]]= raw_value

    except FileNotFoundError:
        print(f"This file {path} was not found.")

    return list_of_events



def main():
    file = ics_file
    call = read_ics(file)
    for event in call:
        print(event)


if __name__ == "__main__":
    main()


