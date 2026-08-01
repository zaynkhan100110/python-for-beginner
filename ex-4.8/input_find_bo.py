



# this file contain how to find a perticuler letter from a user input



print ("Type some words with 'o' (small o in it)")  # just a normal print and string value within it
in_show = 'Type your answer : '  # another normal string to show/guide the user and assign to a variable
take_input = input(in_show)  # now time to take input with input function and inside the input function type the variable you want show (just a decorate). the assign the result to a new variable
print ("The letter 'o' (small o is written in number) " + str(take_input.find('o')) + ' by word count')  # then time to print using (awesome) print function and inside the print function i added frist strings to decorate then then (+) sign to add value beside the decorate string (since the value from find function would be int we can't print like normal string) so first a str function to change the value int to str then the variable i want to find string from and add the find funtion and inside the find function i added the string/letter to find then again (+) sign to add more decorate text/strings and just add some (boom) it prints
# everything is fine but it finds and print the result in slicing from (count from 0 so if the letter is in place 5 it will print 4)
