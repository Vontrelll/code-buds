from load_roster import parse_line, load_roster
from assign_rides import parse_driver_line, load_drivers



if __name__ == "__main__":
    
    driver = parse_driver_line("Coach Tay, 2")

    assert driver["driver"] == "Coach Tay"
    assert driver["seats"] == 2

  
    try:
        driver = parse_driver_line("Coach Tay, two")
        assert False, "Bad driver line should have raised value error"
    
    except ValueError as e:
        # Expected failure
        pass

    kid = parse_line("1. darvon(12) - chicago")

    assert kid["name"] == "darvon"
    assert kid["age"] == 12
    assert kid["pickup"] == "chicago"

    try:
        kid = parse_line("1. darvon 12 - chicago")
        assert False, "Bad kid line should have raised an error"

    except ValueError as e:
        # Expected Failure 
        pass
    
    
    load_drivers = load_drivers("bad_drivers.txt")
    assert len(load_drivers) == 2

    load_roster = load_roster("bad_roster.txt")
    assert len(load_roster) == 2
        

    print("All parse and load checks passed!")





   



