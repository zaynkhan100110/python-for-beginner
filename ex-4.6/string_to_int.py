



# this file contain how can you change a string to a int
print ("Enter a random number to get multiply of that number")  # just a normal print for user instruction
show_u = input( 'Your answer : ')  # take user input and assign to a variable
str_int = int(show_u) * 2  # take user input (string) text and change to (int) number also multiply with ( 2 )
i = str(str_int)  # i change back that int to str
print ("your number with multiply is : "+i)  # now print the result


# this can lead an error if user use numbers with decimal (no worry for that see/use string_to_float.py file
