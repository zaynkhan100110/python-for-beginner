




# this file contain how to check specific value/element exist or not






captains = {}  # an empty dictionary can be created by just '{}'
captains['Enterprise'] = 'Picard'  # using third braces '[]' i tell that take the elememt inside '[]' third braces and give postion as key
                                   # inside the dictionary (which is followed by/we first created one otherwise it will return an error)
                                   # and then use '=' equal sign to set a value to the key (what comes after the key with '='
                                   # those get treats as a value of their keys)
captains['Voyager'] = 'Janeway'
captains['Defiant'] = 'Sisco'



# just ckeck for value/s existence and print on condition
if 'Enterprise' in captains != False:
 print ("Enterprise exist")
else:
 captains['Enterprise'] = 'unknown'
if 'Discovery' in captains != False:
 print ('Discovery exist')
else:
 captains['Discovery'] = 'unknown'
 print ("Discovery wasn't exist")


