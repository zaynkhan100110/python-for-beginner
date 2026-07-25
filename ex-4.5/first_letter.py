



# this file how to take input an print first letter as uppercase and print that letter on display


user_prompt = "Tell me your password:"  # just a string with value assign to the variable
show_the_user = input(user_prompt)  # just take the input while orint the prompt we create earliar
cut_determine = show_the_user[:1]  # just extract the first letter from user input and assign to a new variable
print ("The first letter you entered was: "+cut_determine.upper())  # last just print with upper case



# just for curious


#variable = "Tell me your password : "
#variable = input(variable)
#variable = variable[:1]
#print ("Your latter was : "+ variable.lower())  # i just replace upper case to lower case

# Note : you can have multiple value in a same variable (since strings can be change but variable not)
