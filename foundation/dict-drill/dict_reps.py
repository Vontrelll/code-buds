
def list_to_tuples(two_lists):
    new_dict = {}

    for list in two_lists:
        new_tuple = tuple(list)

        if new_tuple not in new_dict:
            new_dict[new_tuple] = "ok"
            

    return new_dict
    


def aliasing(dict, name, int):

    if name not in dict:
        dict[name] = int
    
    return dict


def length(d):
    count = 0
    for k,v in d.items():
        count += len(v)
    
    return count

def list_strings(name_strings: list) -> dict:
    new_dict = {}

    for name in name_strings:
        if name not in new_dict:
            new_dict[name] = 1

        if name in new_dict:
            new_dict[name] += 1
    
    return new_dict


def appending(team_player: tuple) -> dict:
    new_dict = {}

    for v in team_player:
        if v[0] not in new_dict:
            new_dict[v[0]] = v[1]

def team_player_tuple(lot: list) -> dict:
    new_dict = {}

    for pair in lot:
        if pair[0] not in new_dict:
            new_dict[pair[0]] = []
        
        new_dict[pair[0]].append(pair[1])
    
    return new_dict

def only_key(tup_list: list)-> dict:
    new_dict = {}
    if tup_list[0] not in new_dict:
        new_dict[tup_list[0]] = tup_list[1]
    
    return new_dict

input = [("a", 1), ("b", 2), ("a", 99)]
