



# this file contain how to ask a user fo repeatly enter and break if the conditiion is met



while True :  # just give the 'while' loop a condition that if the condition true (until told to stop)
  take_1 = input('Enter the phrase : ')  # take the user input and assign the result to a variable
  if take_1 == 'q':  # using 'if' statement i am telling the python to check if the user input is (==) equal to the condition or not
     print ('The phrase is correct')  # if the condition is true then print this
     break  # and if the 1st condition is true then break the program and quit the loop and run the rest
  elif take_1 == 'Q':   # using 'if' statement i am telling the python to check if the user input is (==) equal to the condition or not
     print ('The phrase is correct')   # if the condition is true then print this
     break  # and if the 1st condition is true then break the program and quit the loop and run the rest
  else:  # and if the user input doesn't meet any of the the condition then the program comes to this section
     print ('The phrase is incorrect ! Try again')  # and if the progra comes to this section print this to user display and since the user input doesn't meet the true value so this section will jump again to the loop again


# this is an infinite loop until the user input meet the condition
