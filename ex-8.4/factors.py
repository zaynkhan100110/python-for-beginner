








# this file contain how to find factors in numbers and print them


print ('')  # just a new blank line space


take_1 = int(input("Enter a positive number : "))  # just taking input from user and make that value to int ad assign to a variable

print ("")

ground = 1  # set a minimum/ground value and assign to a variable

for ground in range (take_1):  # define a loop with 'for' loop that function should play from ground to the user input and (:) colon to close the signature
   ground = ground + 1  # for loop i use addition with the ground evrytime the python call this loop the ground will get addition with the present value and will be added to that present value (i.e. present value 1 + 1 = new present value 2)
   def cp (take_1, ground):  # define a function and set 2 parameters to except and complete the signature with (:)
     calcu = take_1 % ground  # write the function logic that the first value/user input will get modulus with another value and assign to a variable
     return calcu  # now to close the function use return and the variable need to return
   if cp(take_1, ground) == 0:  # now using if function calculate the 'user input and the ground' using custom defined function and set a condition to if that equal (==) to '0'
    print (f"{ground} is a factor of {take_1}")   # if the 'if' is true then print this


