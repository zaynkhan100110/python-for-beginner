





# this file contain how to use boolean to print with condition




print ('')  # just a blank new line space

print ("I'm thinking of a number between 1 and 10. Guess which one")  # just display the user some guide

print ("")


take_1 = int(input("Enter a number : "))  # take input from user and convert that to int and assign to the variable
# 1st
if take_1 != 3:  # set a condition 'if the variable (holds user input) is not equal to (max value) 3
  print ('You lose')  # if 1st condition is true then print this
# 2nd
else:  # if 1st condition is not true then come to this
  print ("You win")  # if 2nd condition is true then print this
