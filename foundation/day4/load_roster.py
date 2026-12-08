

def parse_line(line):
    # number check
    number_split = line.split(".", maxsplit=1)
    if len(number_split) != 2:
        raise ValueError("The number is missing its separator.")
    number = number_split[0].strip()

    if not number:
        raise ValueError("The listing number is missing.")

    # Name check
    name_split = number_split[1].split("(")
    if len(name_split) != 2:
        raise ValueError("The name is missing its separator.")
    name = name_split[0].strip()
    if not name:
        raise ValueError("Please input a name.")

    # Age check
    age_split = name_split[1].split(" - ")

    if len(age_split) != 2:
         raise ValueError("The age is missing its separator.")

    age_strip = age_split[0].strip()[:-1]

    if not age_strip:
        raise ValueError("Please input kid's age.")
    try:
         age = int(age_strip)
        
    except ValueError as e:
        raise ValueError("Age isn't a whole number.")
        
    # location check
    pickup = age_split[1].strip()
    if not pickup:
         raise ValueError("The pickup is missing.")
    
    return {"name": name, "age": age, "pickup": pickup}
    

def load_roster(path):
        list_of_kid_dicts = []
        try:
            with open(path, "r") as f:
                for num, line in enumerate(f, start=1):
                    line = line.strip()
                    if not line:
                        continue
                    list_of_kid_dicts.append(parse_line(line))
        except ValueError as e:
            print(f"Skipped line: {e} in {path}")
        
        except FileNotFoundError:
            print(f"Could not open {path}.")
            return None

        return list_of_kid_dicts



def group_by_pickup(kids):
    new_kids_dict = {}
    for kid in kids:
        kid_spot = kid["pickup"]
        if kid_spot not in new_kids_dict:
            new_kids_dict[kid_spot] = []
        new_kids_dict[kid_spot].append(kid["name"])
    
    return new_kids_dict


def main():
    roster = load_roster("bad_roster.txt")
    if not roster:
        return
    
    grouped_kids = group_by_pickup(roster)

    for spot, names in grouped_kids.items():
        print(f"{spot}: {len(names)} kids.")
        for name in names:
            print(f"    {name}")


if __name__ == "__main__":
    main()

