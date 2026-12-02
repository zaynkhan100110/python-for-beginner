

# this file contain how to write random poem using python



import random  # import random module (for use random lib)

# the list/s from quc./book
nouns = ['fossil', 'horse', 'aardvark', 'judge', 'chef', 'mango', 'extrovert', 'gorilla']
verbs = ['kicks', 'jingles', 'bounces', 'slurps', 'meows', 'explodes', 'curdles']
adjectives = ['furry', 'balding', 'incredulous', 'fragrant', 'exuberant', 'glistening']
prepositions = ['against', 'after', 'into', 'beneath', 'upon', 'for', 'in', 'like', 'over', 'within']
adverbs = ['curiously', 'extravagantly', 'tantalizingly', 'furiously', 'sensuously']


# define the function for get the random values/elements from 'list'
def ra (x):  # define the fuction which only except one perameter
 rand = []  # make an empty 'list' (cuz the random choice returns 'str' and doesn't automatically create list)
 for nou in x:  # set loop for go round through the input 'list'
  ran =  random.choice(x)  # then choose the random value/element from 'list' and assign to a variable (for store the value we need 3 values/elements)
  rand.append(ran)  # then add the values/elements to the empty 'list' we had created using 'append'
  if len(rand) == 3:  # now set a condition that 'if' the 'list' values/elements counts '3' then this condition will be 'True' (since the loop will run for every values/elements in the 'lists')
   return rand  # if the condition is 'True' then 'return' the result to the function



# define another function for set the sentence right with vowel
def v_c (x):  # define a function which will except one perameter
 vowels = ['a', 'e', 'i', 'o', 'u']  # a 'list' contains vowels/values need look for and assigned to a variable
 if x[0][0] in vowels:  # set condition 'if' the input charecter from a element/value from a 'list' 'is' exist in 'list' we need to look for (vowel here) then this '1st' condition is 'True'
  return 'An'  # if the '1st' condition is 'True' then 'return' this
 else:  # 'or' 'if' the '1st' condition is not 'True' 'or' 'False' then this '2nd' condition will be 'True'
  return 'A'  # 'if' the '2nd' condition is 'True' then 'return' this



# getting and storing 'random' values/elements and assigning to their appropriate variable
nou = ra(nouns)  # getting and storing noun value/elements
ver = ra(verbs)  # getting and storing verb values/elements
adj = ra(adjectives)  # getting and storing adjective values/elements
pre = ra(prepositions)  # getting and storing preposition values/elements
adv = ra(adverbs)  # getting and storing adverb values/elements



# just print with 'f string'
print (f"{v_c(adj)} {adj[0]} {nou[0]}  ")
print ('')
print (f"{v_c(adj)} {adj[0]} {nou[0]} {ver[0]} {pre[0]} the {adj[1]} {nou[1]}")
print (f"{adv[0]}, the {nou[0]} {ver[1]}")
print (f"the {nou[1]} {ver[2]} {pre[1]} a {adj[2]} {nou[2]}")
