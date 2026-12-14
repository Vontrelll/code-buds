from file_functions import read_room_file, read_team_file
from study_rooms import group_by_team, assign_rooms

if __name__ == "__main__":
    
    group_of_dictionaries = [
    {"student": "Ruby", "team": "Robotics", "session": "Tuesday"},
    {"student": "Ben", "team": "Coding", "session": "Monday"},
    {"student": "Omar", "team": "Coding", "session": "Tuesday"},
    {"student": "Ivy", "team": "Coding", "session": "Wednesday"},
    {"student": "Kai", "team": "Coding", "session": "Thursday"},
    ]

    expected = {"Robotics": ["Ruby (Tuesday)"], "Coding": ["Ben (Monday)", "Omar (Tuesday)", 
    "Ivy (Wednesday)", "Kai (Thursday)"]
    }

    assert group_by_team(group_of_dictionaries) == expected, "Students should be grouped by team in file order"
    

    grouped_teams = {"Robotics": ["Ruby (Tuesday)"], "Coding": ["Ben (Monday)", "Omar (Tuesday)", 
    "Ivy (Wednesday)", "Kai (Thursday)"], "Debate": ["Jack (Thursday)", "Pilson (Friday)"],}

    good_rooms = [
    {"room": "Room A", "seats": 3},
    {"room": "Room B", "seats": 2},
    {"room": "Room C", "seats": 1},
    ]

    room_list= [
            {"room": "Room A", "seats": 3, "left": 0, 
            "teams": [("Robotics", ["Ruby (Tuesday)"]), 
            ("Debate", ["Jack (Thursday)", "Pilson (Friday)"]) ]},
            {"room": "Room B", "seats": 2, "left": 2, 
            "teams": []},
            {"room": "Room C", "seats": 1, "left": 1, 
            "teams": []},
            ]
    no_room_list = [("Coding", ["Ben (Monday)", "Omar (Tuesday)", "Ivy (Wednesday)", "Kai (Thursday)"])]
    expected = (room_list, no_room_list)
    assert assign_rooms(grouped_teams, good_rooms) == expected, "Should return a room list with teams and players and a no room list of teams/players without a room"

    file = "bad_file.txt"

    expected = [], [], "missing"

    assert read_room_file(file) == expected, "should read a message 'missing"

    empty_file = "empty_file.txt"

    expected = [], [], "empty"

    assert read_room_file(empty_file) == expected, "should read a message 'empty"
    print("All test have passed")

    bad_file = "rooms.txt"
    good,bad,status = read_room_file(bad_file)
    expected = [(4, "seats must be a number"),  (6, "missing room")]
    

    assert bad == expected, "Should return the nad lines into a list"