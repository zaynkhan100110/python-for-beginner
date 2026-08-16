



# this file contain how to find random number and calculate untill 10000 and print avarage



import random  # import random module to use random colletction


sumq = 0  # set a ground

def roll():  # defining a function as asked on question
 cal = random.randint(1, 6)  # set the perametar to (1 to 6) (it will only count 1 to 6) and assign the result to a variable
 return cal  # close the function and return the variable (holds the result)


for dice in range (10000):  # set count range to (10000 as asked in question)
 dice_count = roll()  # collect the result of random in a variable
 if dice_count != 0:  # set a condition if the dice count have any (0)'s or should not be (0)'s 
  sumq = sumq + dice_count  # get the collected random numbers and add (0) (remember we set a ground so it's doesn't add any value but make a sum of all random results) and assign the result to a variable


print (sumq / 10000)  # then just print the sum (all random numbers sum) and divide it to the numbers number or count number to get the avarage rolled



