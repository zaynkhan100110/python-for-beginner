




# this file contain take user input (int) and use power (Exponents) to give a result


print ('Note : Type only normal numbers without decimal point')  # just a guide for user
print ('')  # just a normal blank line space
take_1 = input ("Enter first to power from : ")  # just a input function to take user input (int) and inside the input function i added some strings to guide the users and assign the result to a variable
take_2 = input ('Enter second to power to : ')  
change_1 = int(take_1)  # int function to change str (from input function) and inside of int function i added the variable (contain user input) and assign to a variable
change_2 = int(take_2)
power = change_1 ** change_2  # power up those two variable (holds int value user input) using (**) Exponents and assign the sum to a new variable
print (f"{take_1} to the power of {take_2} = {power} \n \n \n power means {take_1} ** {take_2}")  # for print out the result i use print function and inside of print function i added f string cuz i want to print out user input + sum + decorated text and adding those also need to change those int value to string. so to skip all those works i just use f string (easy and simple)

