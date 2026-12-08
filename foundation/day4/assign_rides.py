from os import path
from load_roster import load_roster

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
            raise ValueError("the seat count isn't a whole number.")
        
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

def assign_rides(kids, cars):
    unassigned = []

    for kid in kids:
        for car in cars:
            open_seats = seats_left(car)

            if open_seats > 0:
                car["riders"].append(kid["name"])
                break
        else:
            unassigned.append(kid["name"])
    return unassigned


def main():
    kids = load_roster("roster.txt")
    drivers = load_drivers("driverss.txt")

    if kids is None:
        return 

    if not kids:
        print(f"There are 0 kids that need pickup, check {kids}.")
        return
    
    if drivers is None:
        return 

    if not drivers:
        print(f"There are 0 drivers available, check {drivers}")
        return

    unassigned_kids = assign_rides(kids, drivers)

    for driver in drivers:
        print(f"{driver['driver']}: {len(driver['riders'])}/{driver['seats']}")
        for kid in driver['riders']:
            print(f"   {kid}")
        
    if unassigned_kids:     
        print("No Ride:")
        for kid in unassigned_kids:
            print(f"   {kid}")

    else:
        print("Everyone has a ride.")


if __name__ == "__main__":
    main()