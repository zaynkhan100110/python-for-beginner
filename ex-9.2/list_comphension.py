



# this file contain how you can get elements lengths from a list





breakfast = "eggs,fruit,orange,juice"  # just assign some 'str' to a variable
breakfast = breakfast.split(",")  # convert those 'str' to 'list' using '.split()' folowwen by the variable (holds the 'str') and inside ( () ) of '.split()' enter which is the similer on every 'str' that can be focus to split them. i use ',' (comma) since they all have that. (you can even 'split' with blank space/s) remember to use that 'split' elements (',' comma here) inside ("") quotation mark/s since they are 'str'
# in past few programs i told you that you can remove the assignin variable in 2nd line. But don't do that in this program !!!
lengths = [len(element) for element in breakfast]  # first i need to get the length of element (so i use 'Len()' and inside of the 'len()' the variable i set in 'for' loop). and since i need to get length of each element i can use 'for' loop then a random name (i use 'element' here) then 'in' then the variable (holds all the elements i need to get lengths from. (noice i don't use (:) 'colon' here instead warp the whole line inside ( [] ) third braces to tell this is going to a list also (otherwise you will hit error). and assign the result to a new variable. Note : It's ok to get 'error' even i get several errors while working in this line and at last hope i need to see how i need to write (but there is is one more error i get after see the book that is i get '+1' value after first element. i.e. 1st i get '4' which is valid but after that i get '6' instead '5' then '7' instead '6' and '6' instead '5' cuz those were 'str' and 'str' prints everything even the white spaces ' '. i were give space after every element so that's why i get '+1' with elements after first element)
print (lengths)  # just print
