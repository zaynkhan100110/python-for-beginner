





def invest (capital, rate):
  capital = capital * rate / 100
  return capital







capital = int(input("Enter Capital : "))
rate = float(input("Enter Rate : "))
years = int(input("Enter Years To Calculate : "))





sub_years = 0
years = years + 1

while sub_years < years:
  sub_years = sub_years + 1
  capital = capital + invest(capital, rate)
  if sub_years == years:
     break
  print (f"Year : {sub_years} The capital {capital:.2f}")




