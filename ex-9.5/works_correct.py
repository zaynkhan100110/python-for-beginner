

# this file contain how to write poem in python




import random  # import 'random' module for use 'random' lib

# the 'lists' from quc./book
nouns = ['fossil', 'horse', 'aardvark', 'judge', 'chef', 'mango', 'extrovert', 'gorilla']
verbs = ['kicks', 'jingles', 'bounces', 'slurps', 'meows', 'explodes', 'curdles']
adjectives = ['furry', 'balding', 'incredulous', 'fragrant', 'exuberant', 'glistening']
prepositions = ['against', 'after', 'into', 'beneath', 'upon', 'for', 'in', 'like', 'over', 'within']
adverbs = ['curiously', 'extravagantly', 'tantalizingly', 'furiously', 'sensuously']


# getting 'random' value/element and storing/assigning to individual variable
non1 = random.choice(nouns)
non2 = random.choice(nouns)
non3 = random.choice(nouns)

ver1 = random.choice(verbs)
ver2 = random.choice(verbs)
ver3 = random.choice(verbs)

adj1 = random.choice(adjectives)
adj2 = random.choice(adjectives)
adj3 = random.choice(adjectives)

pre1 = random.choice(prepositions)
pre2 = random.choice(prepositions)

adv1 = random.choice(adverbs)



# defining function to get correct value to put infront of adjective/element/value
def ck (x):  # define a function with one perameter exception
 vowel_l = ['a', 'e', 'i', 'o', 'u']  # a 'list' of values/elements (from here we need to compare and select right value)
# if x[0] in vowel_l != True:  # set a condition 'if' the input element/value start/first charecter that exist 'in' 'list' (from where we need to compare and select right value) and that's 'not' 'equal' to 'True'. Then this '1st' condition is 'True'
 if x[0] in vowel_l:  # set a condition 'if' the input element/value start/first charecter that exist 'in' 'list' (from where we need to compare and select right value). Then this '1st' condition is 'True'
  return 'An'  # 'if' the '1st' is 'True' then 'return' this
 else:  # 'if' the '1st' condition 'is not' 'True' then this '2nd' condition will be 'True'
  return 'A'  # 'if' the '2nd' condition 'is True' then 'return' this




# just print with 'f string'
print (f"{ck(adj1)} {adj1} {non1} \n{ck(adj1)} {adj1} {non1} {ver1} {pre1} the {adj2} {non2}\n{adv1}, the {non1} {ver2}\nthe {non2} {ver3} {pre2} a {adj3} {non3}")
