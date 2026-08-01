


# this file contain how to take user input twice and print difference between them are they integer True or False


take_1 = float(input ("Enter first number : "))  # first i put the input function to take input from the user with some decorated text in it and (i needint/float not str) warp with float function to get only float value from user and assign a variable to save the result
take_2 = float(input ('Enter second number : '))
combine_them = (take_1 + take_2)  # here i just use addition (+) to combine/sum those two float into one and assign to a new variable
check_integer = combine_them.is_integer()  # the main part is integer function to check is the number int/number or not ( this int function also work on float) and assign to a new variable
print (f"The difference between {take_1} and {take_2} is an integer? {check_integer}! \n \n cuz the sum {combine_them} isn't a full number/integer ")  # just print the value with f string so i can print the past variables also with decorated text with


