# this file contain how to work with list/s in real world simulation


# the list/s i get from quc.
  # |
  # |
  # V
universities = [
['California Institute of Technology', 2175, 37704],
['Harvard', 19627, 39849],
['Massachusetts Institute of Technology', 10566, 40732],
['Princeton', 7802, 37000],
['Rice', 5879, 35551],
['Stanford', 19535, 40569],
['Yale', 11701, 40500]
]


# define the function
def enrollment_stats(universities):  # just define a fuction which excepts just '1' perameter
 stud = [loo[1] for loo in universities]  # first use 'for' loop the a name of loop then 'in' (for tell where to get from) then source (the place to get value from. then infront of loop use index notation following with the loop name and inside the index notation i use the value i need to get from the loop (loop = universities {cuz when we use 'loop name and in then the value/universities' then value/s from universities come/copied to the loop and assign the result to a variable
 mone = [poo[2] for poo in universities]  # same as previous just getting the 2nd value/s (in index notation 'since index starts from '0')
#the above '2' variables will create '2' different list/s 
 return stud, mone  # after the loop end just return the both 'list' value/s in a single 'list'



# mean function define
def mean (x):  # define a fuction which excepts just '1' perameter
 cal = sum(x) / len(x)  # then first get the list and calculate/make sum all of value/s from the 'list' then 'divide' with the length of the 'list' values/counts (we have did this to get avarage before) and assign the result to a variable
 return cal  # then just return the value/s in the variable (holds the value of the last result)



# median function define
def median (y):  # define a fuction which excepts just '1' perameter
 y.sort()  # then just sort the 'list' 
 cal = int(len(y)/2)  # first i take the 'sorted' 'list' and 'divided' with '2' (to get to the middle of 'list') then i use 'int()' to cut the decimal/s (if we have unpair number 'list' 'i.e. 3,5,9' those can return 'float' value/s or with decimal/s number/s/value/s which can lead to errors) and then assign the result to a variable
# above line (variable 'cal' return/s then middle position what we need)
 call = y[cal]  # just get the middle position from the 'list' and assign the result to a new variable
 return call  # and just return the variable (holds the final result in this function)

#values will need to be print
sum_of_students = sum(enrollment_stats(universities)[0])  # i call the function (which gives me a 'list' of value/s from a 'list of list/s') and inside of that function i use the 'list of list/s' then i select '1st' (0) 'list' (since that function return/s '2' 'list/s' at onece) using the 'index notation' then calcuulate the 'list' and make 'sum' of that 'list' and assign the result to a variable
sum_of_tution = sum(enrollment_stats(universities)[1])  # same as above just change the 'list' from '1st' (0) to '2nd' (1) and assign the result to a new variable

student_mean_cal = mean(enrollment_stats(universities)[0])  # just can the function (which gives result avarage by 'dividing' 'sum' of the list with 'length' of the 'ist' then inside the function i called another funtion which return/s the 'list' we desire from a 'list of list/s' the inside of that function i added the 'list of list/s' then i specify i need the '1st' 'list' (0) from the result of 'list of list/s' and assign the result to a variable
tution_mean_cal = mean(enrollment_stats(universities)[1])  # same as above just change the desired 'list' from '1st' (0) to '2nd' (1) and assign the result to a new variable

student_median_cal = median(enrollment_stats(universities)[0])  # first i call a function (which return middle value from a 'list') then inside the function i added another function (which return/s the 'list' we desire from a 'list of list/s' the inside of that function) i added the 'list of list/s' then i specify i need the '1st' 'list' (0) from the result of 'list of list/s' and assign the result to a variable
tution_median_cal = median(enrollment_stats(universities)[1])  # same as above just change the desired 'list' from '1st' (0) to '2nd' (1) and assign the result to a new variable


# print/ss starts (lovely part)
print ("******************************")  # just print some decoration
print ('')  # just print a new blank line space
print (f"Total students:    {sum_of_students:,}")  # just print with 'f string' (for print decoration text with variable/s) then i aaded some decorated text and then called a variable (what we defined earlier for print) then along with the variable i added (:) 'colon' (for add some more decoration with logic) then i use (,) 'comma' for print the variable/result with 'comma/s' ({,} 'comma/s' work on thousands format)
print ("")  # just print a new blank line space
print (f"Total tuition:   $ {sum_of_tution:,}")  # the '$' (dollar sign) means nothing but a 'str' here (since we use 'f string')
print ('')
print ("")
print (f"Student mean:      {student_mean_cal:,.2f}")  # here everything is as like previous prints but i added some extra after (,) 'comma' (.2f) which represents that i just need '2' decimal/s maximum (since this variable return/s to many decimal/s point/s)
print ('')
print (f"Student median:    {student_median_cal:,}")
print ("")
print ('')
print (f"Tuition mean:    $ {tution_mean_cal:,.2f}")
print ("")
print (f"Tuition median:  $ {tution_median_cal:,}")
print ("")
print ('******************************')


