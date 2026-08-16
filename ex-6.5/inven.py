




# this file contain how to make erp program to track years ledger

print ('')  # just a normal new blank line space

amount = float(input("Enter the capital : "))  # just taking input from user and change that value to float and assigning to a variable
print ("")

rate = float(input('Enter a fix rate : '))
print ('')

years = int(input("Enter how years want to calculate : ")) 
print ("")

def invest(amount, rate, years):
  amount = amount // rate / years + amount
#  calculat = amount + calculate
  return amount


#for years in range (years):
# years = years + 1
# print (f"Year {years}: {invest(amount, years, rate)}")
 

# same result as above with (for loop) in (while loop)
sub_year = 0
years = years + 1
while sub_year < years:
  sub_year = sub_year + 1
  if sub_year == years:
    break
  print (f"Year : {sub_year} Capital {invest(amount, rate, sub_year)}")
