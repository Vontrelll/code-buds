from dataclasses import dataclass

@dataclass
class Event:
    summary: str
    start: str
    end: str
    all_day: bool 


def read_ics(path):
    inside = False
    list_of_events = []
    
    try:
        with open(path) as f:
            for raw in f:
                line = raw.strip()
                if line == "BEGIN:VEVENT": 
                    inside = True
                    event_dict = {}
                    date_only = False

                if line == "END:VEVENT":
                    inside = False
                    summary = event_dict.get("SUMMARY", None)
                    start = event_dict.get("DTSTART", None)
                    end = event_dict.get("DTEND", None)
                    event = Event(summary, start, end, all_day=date_only)
                    list_of_events.append(event)

                elif inside:
                    if not line or line.startswith("UID:"):
                        continue     

                    split_line = line.split(":", 1)
                    key = split_line[0]
                    value = split_line[1] 
                    if ";" in key:
                        key_two = key.split(";")
                        key = key_two[0]
                        date_only = True 
                    event_dict[key] = value 

                                               

    except FileNotFoundError:
        print(f"This file {path} was not found.")


    return list_of_events



def main():
    sample = "sample.ics"

    call = read_ics(sample)

    for event in call:
        print(event)



if __name__ == "__main__":
    main()


