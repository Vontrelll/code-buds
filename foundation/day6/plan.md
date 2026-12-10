plan, reuse the group by pickup functions by importing it into the assign rides file

then i have to first call the dictionary using the group by pickup function

after which i need to loop through that in the assign rides function checking if the car has enough open seats for the whole group.

if it has enough seats i need to assign that group to the car then i need to stop the loop to prevent group from being added to another car 

if it doesnt match I need to check remaining cars and if no car matches i need to add the complete list of kids to the "No Ride" section 

the new function is assign_group_rides which takes kids list of dictionaries and cars list of dictionaries then returns an unassigned list of kid's names 

main now calls assign_group_rides instead of assign_rides which i deleted

from roster.txt and drivers.txt through load_roster and load_drivers to assign_group_rides then format_plan then saves to ride_plan.txt

I kept all day 5 functions except assign_rides