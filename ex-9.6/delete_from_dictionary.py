



# this file contain how to delete from dictionary











captains = {}  # an empty dictionary can be created by just '{}'
captains['Enterprise'] = 'Picard'  # using third braces '[]' i tell that take the elememt inside '[]' third braces and give postion as key
                                   # inside the dictionary (which is followed by/we first created one otherwise it will return an error)                                         # and then use '=' equal sign to set a value to the key (what comes after the key with '='
                                   # those get treats as a value of their keys)                                                               captains['Voyager'] = 'Janeway'
captains['Voyager'] = 'Janeway'
captains['Defiant'] = 'Sisco'



# just ckeck for value/s existence and print on condition and 'if' don't exist set value to unknown
if 'Enterprise' in captains != False:
 print ("Enterprise exist")
else:
 captains['Enterprise'] = 'unknown'
if 'Discovery' in captains != False:
 print ('Discovery exist')
else:
 captains['Discovery'] = 'unknown'
 print ("Discovery wasn't exist")

print ('')  # just a blank new line space

del captains['Discovery']  # delete the key using the flolowing dictionary (the dictionary i need to delete from) with just simple del key




for enterprise in captains:  # set a 'for' loop to loop over the dictionary
 print (f"The {enterprise} is captained by {captains[enterprise]}")  # just print with 'f string'
print ('')
for enterprise, captain in captains.items():  # set a 'for' loop for loop over the dictionary
  # but new thing is 'we add 2 perameter to loop i a single dictionary to get to different value at once
  # also we add '.items()' followed by the dictionary to get value from (this gonna save time for big production)
 print (f"The {enterprise} is captained by {captain}")
