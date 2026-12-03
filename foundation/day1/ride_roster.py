

def kid_info(name, age, location):

    dictionary = {
        "name": name,
        "age": age,
        "location": location
    }
    return dictionary

def format_kid(kid):
    return f"{kid['name']} ({kid['age']}) - {kid['location']}"


def average_age(kid_list):
     if len(kid_list)<1:
            return 0
     num_of_kids = len(kid_list)

     total_Age = 0 

     for kid in kid_list:
        total_Age+= kid["age"]


     return total_Age/ num_of_kids





def main():
    kid_list = []
    while True:
        name = input("Enter child's name: ")

        if name.lower() == "done":
           break

        while True:
             try:
                age = input("Enter child's age: ")
                new_age = int(age)
                break

             except ValueError:
                print("The age must be a number.")

        location = input("Enter child's pickup location: ")
        add_kid =  kid_info(name, new_age, location)

        kid_list.append(add_kid)

    if len(kid_list)< 1:
        print("no kids yet")
  
    else: 
        with open("roster.txt", "w") as f:
            for num, kid in enumerate(kid_list, start=1):
                line = format_kid(kid)
                f.write(f"{num}. {line}\n")
                print(f"{num}. {line}")
            avg = average_age(kid_list)
        print(f"Kids: {len(kid_list)}")
        print(f"Average Age: {avg:.1f}")

main()

