




# this file contain how you can copy an entire list and assign to a new variable without rewriting





numbers = [4,3,2,1]  # just making a list (super easy)
num_copy = numbers[:]  # this is just normal method to assign to the entire list (using variable) to a new variable. But the interesting part is ( [:] ) which tells the python that you can copy but this shouldn't make any changes to the main/past variable value/s (if you change the value/s next for the sub variable/2nd variable)
#num_copy[2]=5  # this is slice notation which takes the number/value in position '2' from the variable and then '=' to assign then '5' to change existing value in that position to the assigned value
#print (f"{num_copy} {numbers}")  # just printing the variable (holds the value/s) to show you that using the ( [:] ) won't make any changes the past/main variable
 # note the 3rd and 4th lines aren't ask by the the quc. i add them to tech you and also for confirm everything is fine and solid


