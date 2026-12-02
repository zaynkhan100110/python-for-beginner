





# this file contain how to print sum of tuple/s with loop


data = (1,2),(3,4)  # just create two value of tuple and assign one variable to
cl = [sum(lo) for lo in data]  # fisrt i use 'sum()' which literly just calculate the sum of the values and inside the 'sum()' i use the loop name (remember here {i make mistek too many times} not to put any existing variable name/s use the loop name). Then the 'for' loop to loop over the tuple/values (since there is '2' values/elements in tuple). then a loop name then use 'in' to get values/loops from then the variable (holds the value.
# remember 'cl' returns 'sum' of both tuple/value/s into one (i.e. the output of this command is [3, 7])
print (f"Row 1 sum: {cl[0]}\nRow 2 sum: {cl[1]}")  # since we get the sum (no matter if that's in one tuple again we can simply cut and get the value with notation (which i had done here)
# and after using slicing with ([]) it becomes 'list'


