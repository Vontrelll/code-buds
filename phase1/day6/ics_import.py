from dataclasses import dataclass, replace
from pathlib import Path
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
import json, sys, argparse


DAY_NUMBERS = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}
Chicago = ZoneInfo("America/Chicago")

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



def filter_dates(events:list, start_date:date = None, end_date: date = None) ->list[Event]:
    filtered_list = []

    for event in events:
        if isinstance(event.start, datetime):
            new_event = event.start.astimezone(Chicago).date()
        
        else:
            new_event = event.start

        if start_date is not None and new_event < start_date:
            continue

        if end_date is not None and new_event > end_date:
            continue 

        filtered_list.append(event)

    return filtered_list


def event_json(event) -> dict:
    summary = event.summary
    calendar = event.calendar
    all_day = event.all_day
    end = event.end 

    if event.end is None:
        end = None
    elif isinstance(event.end, datetime):
        end = event.end.astimezone(Chicago).isoformat()
    
    else:
         end = event.end.isoformat()

    if isinstance(event.start, datetime):
        start = event.start.astimezone(Chicago).isoformat()
    else:
        start = event.start.isoformat()

    return {"summary": summary, "start": start, 
            "end": end, "calendar": calendar, 
            "all_day": all_day}

def convert_to_json(events: list, pairs: list[tuple], conflicts_only: bool = False):

    outer_list_events = []
    outer_list_pairs = []

    for event in events:
        new_dict_event = event_json(event)
        outer_list_events.append(new_dict_event)
    
    for pair in pairs:
        first, second = pair
        first = event_json(first)
        second = event_json(second)
        outer_list_pairs.append([first, second])
    
    if conflicts_only:
        top_level_dict = {"conflict_count": len(pairs), "conflicts": outer_list_pairs}
    else:
        top_level_dict = {"event_count": len(events), "events": outer_list_events,
                     "conflict_count": len(pairs), "conflicts": outer_list_pairs}

    return json.dumps(top_level_dict, indent=2)

def parser_args(argv=None):
    parser = argparse.ArgumentParser(description = "Inspect family calendars and conflicts.")
    parser.add_argument("files", nargs="+", help= "one or nore .ics files for testing")
    parser.add_argument("--from", dest="from_date", default= None, help="Start date (YYYY-MM-DD).")
    parser.add_argument("--to", dest="to_date", default = None, help="End date (YYYY-MM-DD).")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Print JSON output.")
    parser.add_argument("--conflicts-only", action="store_true")
    return parser.parse_args(argv)


extra_1 = Event(
    summary="Dinner",
    start=datetime(2027, 3, 16, 20, 45, tzinfo=ZoneInfo("America/Chicago")),
    end=datetime(2027, 3, 16, 21, 30, tzinfo=ZoneInfo("America/Chicago")),
    all_day=False,
    calendar="family",
)
extra_2 = Event(
    summary="Piano",
    start=datetime(2027, 3, 18, 17, 30, tzinfo=ZoneInfo("America/Chicago")),
    end=datetime(2027, 3, 18, 18, 30, tzinfo=ZoneInfo("America/Chicago")),
    all_day=False,
    calendar="family",
)




sample = [
    Event(summary="Spring Break", start=date(2027, 3, 16), end=date(2027, 3, 17), all_day=True, calendar="family"),
    Event(summary="Late UTC Call", start=datetime(2027, 3, 17, 1, 30, tzinfo=ZoneInfo("UTC")), end=datetime(2027, 3, 17, 2, 0, tzinfo=ZoneInfo("UTC")), all_day=False, calendar="family"),
    Event(summary="Practice", start=datetime(2027, 3, 18, 17, 0, tzinfo=ZoneInfo("America/Chicago")), end=datetime(2027, 3, 18, 18, 0, tzinfo=ZoneInfo("America/Chicago")), all_day=False, calendar="teams"),
]

sample_conflicts = [
    (sample[1], extra_1),  # Late UTC Call (8:30-9:00 PM CT) vs Dinner (8:45-9:30 PM CT)
    (sample[2], extra_2),  # Practice (5:00-6:00 PM CT) vs Piano (5:30-6:30 PM CT)
]




def main(argv=None):
    args = parser_args(argv)
    real_files = []
    start_date = None
    end_date = None

    if args.from_date is not None:
        try:
            start_date = date.fromisoformat(args.from_date)

        except ValueError:
            print(f"Error: invalid date '{args.from_date}' (expected YYYY-MM-DD)", file=sys.stderr)
            return 1
    
    if args.to_date is not None:
        try:
            end_date = date.fromisoformat(args.to_date)
            
        except ValueError:
            print(f"Error: invalid date '{args.to_date}' (expected YYYY-MM-DD)", file=sys.stderr)
            return 1
    
    if start_date is not None and end_date is not None and start_date > end_date:
        print("Error: start date is after end date.", file=sys.stderr)
        return 1


    for f in args.files:
        if Path(f).exists():
            real_files.append(f)

    if len(real_files) == 0:
        print("Error: no matching files found.", file=sys.stderr)
        return 1


    call1 = merge_calendars(real_files)
    call2 = filter_dates(call1, start_date, end_date)
    call3 = conflict_check(call2)

    if args.as_json:
        print(convert_to_json(call2, call3, args.conflicts_only))
    
    else:
     if not args.conflicts_only:
        print(len(call2))
        for event in call2:
            print(event)
        
     print(len(call3))
     for conflict in call3:
        print(conflict)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
   
    


