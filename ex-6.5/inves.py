




amount = float(input("Enter the capital : "))
rate = float(input('Enter the fix rate : '))
years = int(input("Enter years to calculate : "))


def invest (amount, rate):
  t_1 = amount * rate
  t_2 = rate % t_1
  t_3 = amount + t_2
  return t_3




print (f"{invest(amount, rate)}")

sub_years = 0
years = years + 1
while sub_years < years:
  sub_years = sub_years + 1
  amount = invest(amount, rate)
  if sub_years == years:
    break
  print (f"year {sub_years} : ${amount}")

#same results as while loop but in for loop

#for years in range (years):

 
#  years = years + 1
#   amount = invest(amount, rate)
#   print (f"year {years} : ${amount}")


