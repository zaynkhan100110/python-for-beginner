






# this file contain how to print with slice notation



food = ["rice", "beans"]   # the third braces ([]) are used for creating 'list' literal. everything goes inside ([]) 'str/int/float' are 'list'. then inside i added two 'str' and assign the result to the variable
food.append("broccoli")  # the '.append()' are used for adding element (remember just one single element) at the end of the 'sequence/line'and inside the ( () ) perenthes you new element you want to add folowwing with the variable (holds the 'list')
food.extend(["bread", "pizza"])  # the '.extend()' are used for adding multiple elements at end of the 'sequence/list'. inside the ( () ) you have to add ( [] ) for tell this 'list' gonna add on the 'list' which is folowwed by thr (.) with the 'extend()'

slice_notation = food[4:5]  # extracts the subsequence using slice notation (don't tell me you forget !)
slice_index = food[-1]  #  getting the last two elements with slice notation (did you forget ?)
print (slice_index)  # just print

