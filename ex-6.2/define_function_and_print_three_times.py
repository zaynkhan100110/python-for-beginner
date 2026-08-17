





# this file contains how you can make a function and print 3 times of entered number with it


def cube(x):  # the (def) stands for define which define a function and after the def we have our function name and inside of parenthes ( () ) i added perameter/s (i.e. how many inputs are expected) and lastthe (:) colon otherwise you will get error
    multiply = (x*x*x)  # since i get question to make three times of etered number so i just use (*) multiply three times to make that entered number three times  and assign to a variable
    return multiply  # now i just want get the value/result of the function i use (return) and then the variable (holds the funtion) to get the value/result of that variable
# the function ends here 



# the two lines of code below is just to print 
get_three_times = cube(2)  # now here i just call the function and inside of the function i use int value 2 to print 3 times of it which is 2*2*2 = 8 and assign the result to a variable
print (get_three_times)  # just print the variable



#print ('')  # just blank new line space

#take_1 = float(input("Enter number/s to get print 3 times of that \n \nEnter Your Number/s : "))  # just taking input from user with decorated text and change that str to float then assign to a variable
#print ("")
#print (f"Your Entered number/s is {take_1:,} and 3 times of that is {cube(take_1):,}")  # just print with f string and inside f string one of variable call i call my function from up i build and inside that i call the variable (holds float value)
