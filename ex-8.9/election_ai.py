



# this file contain the election game by ai



import random  # just import random module

a_wins_times = 0  # set a ground


for election in range (10_000):  # set a loop
 Region_1 = random.random() < 0.87  # use random.random library to choose '0' or '1' and set if the result is less that the condition '0.87' and assign the result to the variable
 Region_2 = random.random() < 0.67
 Region_3 = random.random() < 0.17

 total_wins = Region_1 + Region_2 + Region_3  # counting total result/votes/flips

 if total_wins >= 2:  # check if the 'a' party wins '2' of region if it's
  a_wins_times  = a_wins_times + 1  # increse the counter (untill '10000')


print (a_wins_times / 100)  # print the total votes/flips/result and divide with '100' to get a parcentage from '0' to '100'



# note this answer i get from ai (ofcourse not the comments)
