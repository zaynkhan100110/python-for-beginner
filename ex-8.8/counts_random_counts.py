
import random  # import random module to work with random ness

total = 0  # set a ground 

for out_counter in range (10_000):  # set the maximum count range to '10_0000'
 count_more = 0  # set another ground for count
 flip_1 = random.choice(["head", "tail"])  # first random flip that always flip (onece) and assign the result to the variable
 while True:  # set a conditional point for loop
  flip_2 = random.choice(["head", "tail"])  # time to flip to the other side which
  count_more = count_more + 1  # count onece more and assign a the same variable to keep going
  if flip_1 == flip_2:  # and the condition is first flip is equal to the second flip
   count_more  # now if the previous condition is true then count onece more
  else:  # or if something else or what we need (the other side of flip) then come to this part
    total = count_more + total + 1  # now time to collect the counts (first we collect the second flips {count_more} then add a {0} 'same variable name' and add {1} remember the first flip which is always one) and assign the result to the variable
    break  # time to break the loop (cuz we get everything we need let's get out) using break

final = total / 10_000  # now time to find the avarage using the total of the flips divided by total numbers of loops count and assign the result to the variable
print (final)  # now time to serve the result (just print the variable [holds the total result} man)





