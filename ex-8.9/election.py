

# this file contain an election simulation



import random  # import the random module

# Region 1 starts here

def master_1 ():  # define a function
 ground = 0  # set a ground
 for flips in range (10_000):  # set a count range
  if random.random () < 0.87:  # check if the random.random() (always return 0 or 1) returns to less than the condition '0.87'
   ground = ground + 1  # increse the loops
 return ground  # return the result



Region_1 = master_1()  # just call the function (since random.random() doesn't except/take any perameters) and assign the result to the variable
reg1 = Region_1 / 100  # divide the variable with '100' to get '0' to '100' results/counts






# Region 2 starts here

def master_2 ():
 ground = 0
 for flips in range (10_000):
  if random.random () < 0.65:
   ground = ground + 1
 return ground



Region_2 = master_2()
reg2 = Region_2 / 100



# Region 3 starts here

def master_3 ():
 ground = 0
 for flips in range (10_000):
  if random.random () < 0.17:
   ground = ground + 1
 return ground



Region_3 = master_3()
reg3 = Region_3 / 100



total3 = (reg1 + reg2 + reg3) / 100  # getting the all regions results into 1 place and assign to a variable
if total3 > 1.50:  # check for if the result is more than the draw
 print (f"Team 'a' wins the election \n \nif we set 1 region to 10 points then Team 'a' wins with point {total3*10:.0f}")  # print th results with decorated text
else:  # if the 'if' condition isn't true then come to this
 print (f"Team 'b' wins the election \n \nif we set 1 region to 10 points then Team 'b' wins with point {total3*10:.0f}")





#  are thinking why i don't add comments in every regions/lines/program (really) cuz they do the same thing with the same logic so just adding the extra comments will just consume my time amd some electriccity
