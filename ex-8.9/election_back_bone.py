




# this file contain how to simulate an election point (on a single party)



import random  # import random module to use random library

def master():  # define a function
 ground = 0  # set a ground
 for count in range (10_000 ):  # set counter loop
  if random.random() == 1:  # set condition to be true
   ground = ground + 1  # if the condition is met then increse the loop and assign variable to take the value
 return ground  # return the result




Region_1 = master()  # call the function and set a variable to take the result
Region_2 = master()
Region_3 = master()
print (f"Region 1 : {Region_1/100:.0f} parcent chance of winning ")  # print the result of variable (holds the counts of flips) and divide with '100' to get result to '100 times (we don't want to print '5000' or '4000') and we also don't need the decimal numbers (since we divide with '100' we will get two decimal numbers) and add some decorated text
print (f"Region 2 : {Region_2/100:.0f} parcent chance of winning ")
print (f"Region 3 : {Region_3/100:.0f} parcent chance of winning ")
