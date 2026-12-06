# 1. darvon (12) - chicago

from uuid import NAMESPACE_URL


def parse_line(line):
    number_split = line.split(".", maxsplit=1)
    name_split = number_split[1].split("(")
    age_split = name_split[1].split(" - ")
    location = age_split[1].strip()
    age = int(age_split[0].strip(")"))
    name = name_split[0].strip()
    return {"name": name, "age": age, "pickup": location}

def load_roster(path):
    try:
        list_of_kid_dicts = []
        with open(path, "r") as f:
            for line in f:
                clean_line = line.strip()
                if not clean_line:
                    continue 
                kid = parse_line(clean_line)
                list_of_kid_dicts.append(kid)

    except FileNotFoundError:
        print("No roster yet. Run day 1 first.")
        return []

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
    roster = load_roster("roster.txt")
    if not roster:
        return
    
    grouped_kids = group_by_pickup(roster)

    for spot, names in grouped_kids.items():
        print(f"{spot}: {len(names)} kids.")
        for name in names:
            print(f"    {name}")


if __name__ == "__main__":
    main()

