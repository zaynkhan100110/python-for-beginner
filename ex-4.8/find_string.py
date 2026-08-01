


# this file contain more experiments details about find function


print ('string' .find(" s") )  # i just add a space before the letter i wanted to find
# upper code will also return result (-1) cuz there no space before (s)



print ('')

variable = 'last was awesome'  # just an string value assign to a variable
print (variable.find("L") )  # normal print function and inside of that print function i call the variable (holds the value of string) and then the find function and inside of that find function i add string to find (L) which isn't match with the string  i wanted to search. so at the result i will get (-1)


print ('')

variable2 = "Strings are cool"  # just a string value assign to a variable
backbone = variable2 .find("s")  # i call the variable and use find function to find a letter from the sting ans assign the result to a new variable
print (backbone)  # and last just print
# this will return result (6) on screen cuz the find function ( .find() ) don't just look first letter of a string (what you enter to look from) he search entire string to find


print ("")



str_int_value = "20"  # just a normal string with numerical value in it then assign the result to a variable
mixed_up = str_int_value  .find(2)  # i call the variable and use find function to search the number (str) using a number (int) and there you are get (type error) error. python can't mixed str with int since you use str in variable value first then int in find function
print (mixed_up)  # just print










