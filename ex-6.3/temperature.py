





# this file contain how to take input and convert a float (Celsius to  Fahrenheit)

print ("")  # just a normal blank line space
def convert_cel_to_far(C):  # just rhe signature with function name and the perameters
    F = C * 9/5 + 32  # the formula to get cel to far
    return F  # then retuen the value to the function
# function ends here


take_1 = float(input("Enter the Celsius (°C) to get Fahrenheit (°F) \n \nEnter (°C) Here : "))  # just take the input with decorated text and change the str to float and assign the value to a variable
print ('')
print (f"The entered Celsius value {take_1}°C is equal to Fahrenheit {convert_cel_to_far(take_1):.2f}°F")  # just print with f string with the function call and inside the function call i added the variable (holds the user input float value)


print ('')


# this part conatin (Fahrenheit to Celsius)

print ("")  
def convert_far_to_cel(F):
    C = (F - 32) * 5/9  # the formula to get far to cel
    return C 
# function ends here


take_2 = float(input("Enter the Celsius (°F) to get Fahrenheit (°C) \n \nEnter (°F) Here : "))
print ('')
print (f"The entered Fahrenheit value {take_2}°F is equal to Celsius {convert_far_to_cel(take_2):.2f}°C")




# i didn't added comments next section (far to cel) since they both do work in the same way also this both two section is from the book exercise
