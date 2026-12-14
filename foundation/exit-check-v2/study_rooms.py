from file_functions import read_room_file, read_team_file


def main():
    teams_text = "teams.txt"
    rooms_text = "rooms.txt"

    good_t, bad_t, status_t = read_team_file(teams_text)
    good_r, bad_r, status_r = read_room_file(rooms_text)


    if status_t == "missing":
        print(f"Could not open {teams_text}")
    
    elif status_t == "empty":
        print(f"{teams_text} is empty.")

    
    if status_r == "missing":
        print(f"Could not open {rooms_text}")

    elif status_r == "empty":
        print(f"{rooms_text} is empty.")

    if status_r != "ok" or status_t != "ok":
        return 

    grouped = group_by_team(good_t)
    assigned = assign_rooms(grouped, good_r)

    rooms, no_rooms = assigned

    format_list = []
    title = "Study Room Plan"
    format_list.append(title)
    format_list.append("")
    for room in rooms:
        format_room = f"{room["room"]} ({room['seats']} seats, {room['left']} left)"
        format_list.append(format_room)

        for team in room['teams']:
            format_team = f"  {team[0]}: {", ".join(team[1])}"
            format_list.append(format_team)

    if no_rooms:
        no_room_heading = "No Room"
        format_list.append("")
        format_list.append(no_room_heading)

        for team in no_rooms:
            format_no_room = f"  {team[0]}: {", ".join(team[1])}"
            format_list.append(format_no_room)

        
    if bad_t or bad_r:
        header = "Skipped lines:"

        format_list.append("")
        format_list.append(header)

        for t in bad_t:
            num, reason = t

            format_bad_team = f"  {teams_text} line {num}: {reason}"
            format_list.append(format_bad_team)

        for r in bad_r:
            num, reason = r
            format_bad_rooms = f"  {rooms_text} line {num}: {reason}"
            format_list.append(format_bad_rooms)

    plan = "\n".join(format_list)

    print(plan)

    with open("study_room_plan.txt", "w") as f:
        f.write(plan + "/n")
    
    print("Saved study_room_plan.txt.")




def group_by_team(signups: list)-> dict:
    new_dict = {}
    r_count = 0
    a_count = 0

    for student in signups:
        if student["team"] not in new_dict:
            new_dict[student["team"]] = [f"{student['student']} ({student['session']})"]
            r_count+= 1

        else:
            new_dict[student['team']].append(f"{student['student']} ({student['session']})")
           
    
    return new_dict



def assign_rooms(teams: dict, rooms: list[dict]): 

    no_room = []

    for room in rooms:
        room['left'] = room['seats']
        room['teams'] = []

    for team, players in teams.items():
        num_of_players = len(players)
        for room in rooms:
            if room['left'] >= num_of_players:
                room['teams'].append((team, players))
                room['left'] -= num_of_players
                break

            
        else:
            empty_list = []

            for player in players:
                empty_list.append(player)

            no_room.append((team, empty_list))
    
    return rooms, no_room

if __name__ == "__main__":
    main()