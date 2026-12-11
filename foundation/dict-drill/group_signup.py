def takes_file_return_dict(path):
    with open(path, "r") as f:
        list_of_dicts = []
        for line in f:
            new_line = line.strip()
            if not new_line:
                continue 

            if new_line[0] == "#":
                continue 

            line_info_split = new_line.split(",")

            name = line_info_split[0].strip()
            sport = line_info_split[1].strip()
            day = line_info_split[2].strip()

            new_dictionary = {"name": name, "sport": sport, "day": day}
            list_of_dicts.append(new_dictionary)
    return list_of_dicts

rows = takes_file_return_dict("practice.txt")
for row in rows:
    print(row)
print(len(rows), "rows")


def takes_list_of_dicts_return_dict(dictionaries):
    new_dict = {}

    for dict in dictionaries:
        if (dict["sport"], dict["day"]) not in new_dict:
            new_dict[(dict["sport"],dict["day"])] = []
        
        new_dict[(dict["sport"],dict["day"])].append(dict["name"])
        

    return new_dict


rows = [
    {"name": "Jay", "sport": "Soccer", "day": "Friday"},
    {"name": "Mia", "sport": "Tennis", "day": "Monday"},
    {"name": "Leo", "sport": "Soccer", "day": "Friday"},
    {"name": "Ana", "sport": "Tennis", "day": "Tuesday"},
    {"name": "Mia", "sport": "Soccer", "day": "Friday"},
    {"name": "Kai", "sport": "Tennis", "day": "Monday"},
    {"name": "Jay", "sport": "Soccer", "day": "Friday"},
]

call = takes_list_of_dicts_return_dict(rows)

def main():
    data = takes_file_return_dict("practice.txt")

    if not data:
        print("practice.txt is empty.")
        return 
    
    step_two = takes_list_of_dicts_return_dict(data)

    for dict in step_two.items():
        print(f"{"sport"} on {"day"}: {"name"}")

    print(step_two)

   

if __name__ == "__main__":
   main()
