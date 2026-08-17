







#This file contain how to take input (str) and (int) and display the character at index string





while True:  # defing a loop function (which runs until the condition is met)
 try:  # in while condition we can use the 'try' keyword to prevent crash with using expectation
  take_1 = input("Enter something to get index from : ")  # just take input 'str' from user and assign the result to a variable
  take_2 = int(input("Enter the number of index you want : "))  # take input 'int' from user and assign to a new variable
  print (f"The index you want {take_1[take_2]}")  # print the variable (holds user input 'str' also the 'int') and slice to get the letter user want
  break  # if everything in condition is met without any error then just close/break the program

 except(TypeError, ValueError):  # the 'try' keyword works here along with the 'except' keyword (which tells that we can get some error/s {error/s list in 'except' parameter} only can surpass those error/s which is listed in parameters)
  print ("Enter a valid number")  # if the error trigger hits (except) then print this (but don't break the program and reun again from start)

 except(IndexError):  # same as before 'except' these error/s if occures
    print ("The index number is overflow")  # print this if this 'except' triggers/hits




# this was model produced by ai before 1.5 weeks before (maybe) i writing these (comments on me ofcourse)

