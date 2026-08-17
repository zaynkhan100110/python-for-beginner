






# this file contain how to take user input (int) if user don't enter an (int) throw a promt and ask again to enter (int)




while True:  # set a conditional loop untill break
  try:  # set a try (to get this)
   take_1 = int(input("Enter number/s : "))  # just take nput from user (int) and assign to the variable
  except ValueError:  # if user enter something than (int) then except this error 'ValueError' 
   print ("Try again.")  # if except get execute for user input (something else than the {int})
  else:  # or if the user enter a number then the program will trigger this
   print (f"{take_1}")  # and program trigger this and (else) get executed (if user input number/s) then print the user input with (f string)
   break  # and if the program hit the else (due to {int} input) then break and get out from the loop (while true)

