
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

