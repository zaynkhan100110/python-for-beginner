





# this file contain how to create a function that takes input and doubles and then use that function to create a loop that will make 3 times of number

take_1 = float(input("Enter number : "))  # just taking input and change that to float number

def doubles (x):  # define the function name and expect entry
  make_double = (x * 2)  # take the entry number and multiply with 2 to make double of that input
  return make_double  # return the value/result back to the function and ends the function


print (f"You had entered number {take_1} and it's double is {doubles(take_1)}")  # just printing the variables and decorated text/str with the print f str function



print ('')  # just new blank line space

ni = 2  # defining the specific ground/value (given from question) and assign the value to a variable



print ('')

while ni < 10:  # set a loop signature and set 'while' keyword to tell this is a while loop and set the variable (2) is less than 10 and end the loop signature with (;) colon
  ni = doubles(ni)  # now take the variable (holds the ground value) and make doubles of it with the defined doubles function 
  print (ni)  # now just print then variable
