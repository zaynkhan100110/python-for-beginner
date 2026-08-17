



rate = float(input("Enter rate : "))
amount = float(input('Enter amount : ')) 


def inve (amount, rate):
  cl = amount * rate
  lc = rate % cl
  cll = amount + lc
  return cll


print (f"{amount + inve(amount, rate)}")
