from load_roster import load_roster, group_by_pickup


def parse_driver_line(line):

    split_driver_info = line.split(",")
    if len(split_driver_info) != 2:
        raise ValueError("Expected a name and a seat count separated by a comma.")
    
    driver_name = split_driver_info[0].strip()
    if not driver_name:
        raise ValueError("The driver's name is missing.")

    seat_count_strip = split_driver_info[1].strip()
    if not seat_count_strip:
        raise ValueError("The number of seats is missing.")
    
    try:
        seat_count_int = int(seat_count_strip)

    except ValueError:
        raise ValueError("The seat count isn't a whole number.")
    
    return {"driver": driver_name, "seats": seat_count_int, "riders": []}

def load_drivers(path):
    list_of_drivers = []
    try:
        with open(path, "r") as f:
            for num, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue 
                try:
                    parse_driver = parse_driver_line(line)
                    list_of_drivers.append(parse_driver)

                except ValueError as e:
                    print(f"Skipped line {num} in {path}: {e}")

    except FileNotFoundError:
        print(f"Could not open {path}.")
        return
            
    return list_of_drivers

def seats_left(car):
    total_seats = car["seats"]
    total_riders = len(car["riders"])
    seats_available = total_seats - total_riders

    return seats_available


def main():
    kids_file = "roster.txt"
    drivers_file = "drivers.txt"
    kids = load_roster(kids_file)
    drivers = load_drivers(drivers_file)

    if kids is None:
        return 

    if not kids:
        print(f"There are 0 kids that need pickup, check {kids_file}.")
        return
    
    if drivers is None:
        return 

    if not drivers:
        print(f"There are 0 drivers available, check {drivers_file}.")
        return

    unassigned_kids = assign_group_rides(kids, drivers)
    plan_text = format_plan(drivers, unassigned_kids)
    print(plan_text)

    save_plan('ride_plan.txt', plan_text)


def format_plan(cars, unassigned):
    lines = []

    for car in cars:
        lines.append(f"{car['driver']}: {len(car['riders'])}/{car['seats']}")

        for kid in car['riders']:
            lines.append(f"   {kid}")

    if not unassigned:
        lines.append("Everyone has a ride.")

    else:
        lines.append("No Ride:")
        for kid in unassigned:
            lines.append(f"   {kid}")

    return '\n'.join(lines)

def save_plan(path, plan_text):
    with open(path, 'w') as f:
        full_plan = plan_text + "\n"
        f.write(full_plan)


def assign_group_rides(kids, cars):
    grouped_kids = group_by_pickup(kids)
    unassigned_groups = []


    for group in grouped_kids.values():
        for car in cars:
            remaining_seats = seats_left(car)
            if remaining_seats >= len(group):
                car["riders"].extend(group)
                break 
        else:
            unassigned_groups.extend(group)
    
    return unassigned_groups






if __name__ == "__main__":
    main()
    