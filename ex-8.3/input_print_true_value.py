





# this file contain how to use complex boolean to perform some action



take = input("Enter something : ")  # just take the input from user and assign the result to the variable

take_1 = len(take)  # get the length of input characters with len function ( len() ) and inside of len function ( len() ) use the variable (holds the user input) and assign the result to a new variable
# 1st
if take_1 < 5:  # now set a condition that will compare 'if the user input is less than 5 characters long' using the (<) less than copatators bettween the variable (holds the length of user input and the maximum value '5') and (:) colon to complete the signature
  print ("Your input is less than 5 characters long")  # if the 1st condition is true then print this output
# 2nd
elif take_1 > 5:  # now set another condition that will compare 'if the user input is greater/more than 5 characters long' using the (>) greater than comparators bettween the variable (holds length of user input) and maximum value '5' and (:) colon to complete the signature
  print ("Your input is greater then 5 characters long")  # if the 2nd condition is true then print this output
# 3rd
else:  # if any of condition (1st and 2nd) isn't true then use this and (:) colon to complete the signature
 print ("Your input is 5 characters long")  # if 3rd condition is true then print this
