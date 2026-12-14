q1: reassigns court a to 2 and substracts court b by 1 to 2 then enters 
    court c to 4. it prints the court in the order they are in the dictionary 
    which is court a, 2 court b, 2 court 3, 4 and the len of courts is 3 because 
    there are 3 keys. court A reassigns the key it doesnt create a new one and 
    it doesnt lose its position in the dictionary 

q2: the four lines that print are 
    1. Chess -> 1
    2. Art -> 0
    3. Band -> No Room
    4. Choir -> 1

    Band doesn't get a room because its number is not less than or equal to the 
    room size. choir gets a room because loft has 1 remaining 

q3: the code will print 1, the bug line is the count resetting every time the 
    loop runs and the fix would be to remove the dulplicate inside the loop 
    and only keep the count initialized at the top

q4: print result will show good variable with 2 items and bad variable with 1 item
    len will return 1 since the 3 return variables get packed into a tuple, the crashing
    line gets fixed by adding a third variable since the function returns 3. done 
    does NOT print because lines underneath errors dont run

q5: first line: 
    loft ( 2 seats, 2 left)

    second line:
     annex (3 seats, 1 left)

     third line:
       crashed because it doesnt have a third argument which causes a valueerror

q6: print parts prints "Maya , " "Robotics," and " " print len of parts will be 3
    the trailing comma affects it because it adds another part after it
    last two lines print True for the first and False for the second. last line is 
    False because its missing the comma and the white space. you would need to 
    strip both to make it True 

q7: in the empty list after creating a new key you want to add the student temp
    variable inside so its goes alongside the new key. the bug is the empty list 
    thats not bringing along the students name with the new team key creation. so 
    before the fix its only adding zoe to robotics and its not adding eli to debate

q8: The exact text thats written out is "Study Room PlanRoom A (4 seats, 1 left)"
    because all the lines join into one. the reason being is because we are not pairing 
    each line with a "\n" tag so that it creates its own line and writing to a file 
    doesn't create a newline by default

q9: part 1: yes it works, run is inside study and "out.txt" is created in that same 
    folder

    part 2: this raises a filename error you have to cd into study to run file. might 
    have this wrong. i also don't think out.txt gets created as a result of the 
    filenameerror 

q10: the exact lines are the Loading tools: main as well as the number 5. __name__ 
     is the word "main" that it gets switched to when a file is ran
     when i run test tools it should print the answer 2, inside tools name is "main"
     test tool line stays the same i don't know how deleting one line in one file 
     that has nothing to do with a function, affects something in another file even
     if the initial file imported something to the second file
    