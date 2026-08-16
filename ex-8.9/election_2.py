import random  # import random module



# Region 1 starts here

def master_1 ():  # define a function
 ground = 0  # set a ground
 for flips in range (10_000):  # set loop range
  if random.random () < 0.87:  # check 'random.random()' (random.random() always strays between '0' and '1') is less than the condition '0.87'
   ground = ground + 1  # increse the loop
 return ground  # return loop/flips/result/votes



Region_1 = master_1()  # call the function (function holds everything) and assign the result to the variable
print (f"Region 1 : {Region_1/100:.0f} parcent chance of wining ")  # print the variable (holds the result) and divide with '100' (to get result from '0' to '100' with some decorated text





# Region 2 starts here

def master_2 ():
 ground = 0
 for flips in range (10_000):
  if random.random () < 0.65:
   ground = ground + 1
 return ground



Region_2 = master_2()
print (f"Region 2 : {Region_2/100:.0f} parcent chance of wining ")



# Region 3 starts here

def master_3 ():
 ground = 0
 for flips in range (10_000):
  if random.random () < 0.17:
   ground = ground + 1
 return ground



Region_3 = master_3()
print (f"Region 3 : {Region_3/100:.0f} parcent chance of wining ")



#  are thinking why i don't add comments in every regions/lines/program (really) cuz they do the same thing with the same logic so just adding the extra comments will just consume my time amd some electriccity
