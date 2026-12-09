from assign_rides import format_plan, save_plan

if __name__ == "__main__":
    cars = [
        {"driver": "Coach Tay", "seats": 2, "riders": ["darvon", "darrius"]},
        {"driver": "Ms. Rivera", "seats": 3, "riders": ["maya"]},
        ]
    unassigned = ["marcus", "nia"]
    no_one_left = []

    expected = "Coach Tay: 2/2\n   darvon\n   darrius\nMs. Rivera: 1/3\n   maya\nNo Ride:\n   marcus\n   nia"

    assert format_plan(cars, unassigned) == expected, "Check 1 failed: plan with unassigned kids should end with No Ride: and their names."


    cars_all_placed = [
    {"driver": "Coach Tay", "seats": 2, "riders": ["jalen", "sofia"]},
    {"driver": "Ms. Rivera", "seats": 3, "riders": ["eli", "aria"]},
    ]


    expected = "Coach Tay: 2/2\n   jalen\n   sofia\nMs. Rivera: 2/3\n   eli\n   aria\nEveryone has a ride."

    assert format_plan(cars_all_placed, no_one_left) == expected, "Check 2 failed: plan with everyone placed should end with 'Everyone has a ride.'"


    text = format_plan(cars, unassigned)

    save_plan("test_ride_plan.txt", text)


    with open("test_ride_plan.txt", "r") as f:
        read_file = f.read()
        assert read_file == text + "\n", "Check 3 failed: Saved file doesn't match"


    print("All tests passed.")

