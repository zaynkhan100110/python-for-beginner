



# this file contain how to play with dictionary, random, input and more



import random


capitals_dict = {
    'Alabama': 'Montgomery',
    'Alaska': 'Juneau',
    'Arizona': 'Phoenix',
    'Arkansas': 'Little Rock',
    'California': 'Sacramento',
    'Colorado': 'Denver',
    'Connecticut': 'Hartford',
    'Delaware': 'Dover',
    'Florida': 'Tallahassee',
    'Georgia': 'Altanta'
}



def set2 (x):
  li = list(x)
  state = random.choice(li)
  capital = x[state]
  return  state, capital


print ('')
hint = set2(capitals_dict)
print (f"Hint : {hint[1]} is the capital of {hint[0]}")
print ('')


while True:
 try:
  ran_get = set2(capitals_dict)
  print ('')
  take_1 = input(f"Enter the capital of '{ran_get[0]}'\n\nYour Answer : ").title()
  fixed = ran_get[0]
  if (fixed, take_1) == ran_get:
   print ("\nCorrect\n")
   break
  if take_1 == "Exit":
   print ("\nBye\n")
   break
 except SyntaxError:
  print ('')


