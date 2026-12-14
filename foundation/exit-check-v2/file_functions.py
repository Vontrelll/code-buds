def read_room_file(path):
    good_rooms = []
    bad_lines = []
    status = ["ok", "missing", "empty"]

    try:
        with open(path, "r") as f:
            for num, line in enumerate(f, start=1):
                # checks if lines are empty or start with "#"
                new_line = line.strip()
                if not new_line or new_line.startswith("#"):
                    continue  

                split_line = new_line.split(",")
                if len(split_line) != 2:
                    bad_lines.append((num, f"expected 2 fields, got {len(split_line)}"))
                    continue 

                room_name = split_line[0].strip()

                if not room_name:
                    bad_lines.append((num, f"missing room"))
                    continue   

                try:
                    seats = int(split_line[1])

                    if seats <1:
                        bad_lines.append((num, "seats must be at least 1"))
                        continue
                
                except ValueError:
                    bad_lines.append((num, "seats must be a number"))
                    continue 
                
                good_rooms_dict = {"room": room_name, "seats": seats}
                good_rooms.append(good_rooms_dict)
        
    except FileNotFoundError:
        return good_rooms, bad_lines, status[1]

    
    if not bad_lines and not good_rooms:
        return good_rooms, bad_lines, status[2]
    
    else:
        return good_rooms, bad_lines, status[0]


def read_team_file(path):
    good_signups = []
    bad_lines = []
    status = ["ok", "missing", "empty"]
  

    try:
        with open(path, "r") as f:
            for num, line in enumerate(f, start=1):
                # checks if lines are empty or start with "#"
                new_line = line.strip()
                if not new_line or new_line.startswith("#"):
                    continue  

                split_line = new_line.split(",")
                if len(split_line) != 3:
                    bad_lines.append((num, f"expected 3 fields, got {len(split_line)}"))
                    continue 

                student_name = split_line[0].strip()
                team_name = split_line[1].strip()
                session_day = split_line[2].strip()

                if not student_name:
                    bad_lines.append((num, f"missing student"))
                    continue   

                if not team_name:
                    bad_lines.append((num, f"missing team"))
                    continue   

                if not session_day:
                    bad_lines.append((num, f"missing session"))
                    continue   

                
                good_signup_dict = {"student": student_name, "team": team_name, "session": session_day}
                good_signups.append(good_signup_dict)
        
    except FileNotFoundError:
        return good_signups, bad_lines, status[1]

    if not bad_lines and not good_signups:
        return good_signups, bad_lines, status[2]


    else:
        return good_signups, bad_lines, status[0]


   



    

            


            












