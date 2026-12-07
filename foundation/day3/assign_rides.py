from load_roster import load_roster

def load_drivers(path):
    list_of_drivers = []
    try:
        with open(path, "r") as f:
            for driver in f:
                driver = driver.strip()
                if not driver:
                    continue 

                driver_info = driver.split(",")
                name = driver_info[0]
                stripped_seats = driver_info[1].strip()
                available_seats = int(stripped_seats)
                driver_dict = {}
                driver_dict["driver"] = name
                driver_dict["seats"] = available_seats
                driver_dict["riders"] = []
                list_of_drivers.append(driver_dict)
            
            return list_of_drivers

    except FileNotFoundError:
        print("There is no file available.")
        return []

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
    drivers = load_drivers("drivers.txt")

    if not kids:
        print("There are 0 kids that need pickup, check 'roster.txt'")
        return

    if not drivers:
        print("There are 0 drivers available, check 'drivers.txt'")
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