


# this file contain how to take input a number from user then display that number rounded to teo decimal places


take_1 = input("Enter a number : ")  # just a input function to take input from user and inside of the input function i added some guide for user and assign the result to a variable
str_int = float(take_1)  # changing str (input return) to float
make_round = round(str_int, 2)  # rounding the value of user input/float return by two
print (f"{take_1} rounded to 2 decimal places is {make_round}")  # just print with all variable ( don't ask how you already know about this in previous exercise)
