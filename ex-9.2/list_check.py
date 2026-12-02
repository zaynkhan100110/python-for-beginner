



# this file contain how to check the specify elements exists or not





breakfast = "eggs, fruit, orange, juice"  # just assign some 'str' to a variable
breakfast = breakfast.split(",")  # convert those 'str' to 'list' using '.split()' folowwen by the variable (holds the 'str') and inside ( () ) of '.split()' enter which is the similer on every 'str' that can be focus to split them. i use ',' (comma) since they all have that. (you can even 'split' with blank space/s) remember to use that 'split' elements (',' comma here) inside ("") quotation mark/s since they are 'str'
# you can skip the assigning to a the same variable (like in 2nd line) that's ok for this kind of small program.
if len(breakfast) >= 3:  # check a condition is there '3' or more then '3' elements in this 'list'
 print ("Yes ! We have 3 elements")  # if the 1st condition is ture ten print this
else:  # or if the 1st condition is not true then come here
 print ("No ! We don't have 3 elements")  # and if the 2nd condition hits/true then print this


