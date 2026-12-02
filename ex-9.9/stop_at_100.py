

This file contains the answer od quc 4

cats = 100 # comment in this line if you want to use flexliable input version
em_d = {}


#comment out below two lines to use this program with input version
#cats = int(input("Enter the number's of cats you wanted to visit : "))
#rounds = int(input("Enter how many rounds you wanna make : "))

for cat in range (1, cats + 1):
  em_d[cat] = False


for round_run in range (1, cats + 1): # in this line replace "cats" with "rounds" to use input version
  
  for cat in range (1, cats + 1):
    if cat % round_run == 0:
     em_d[cat] = not em_d[cat]


for cat, has_hat in em_d.items():
  if has_hat:
    print (f"Cat #{cat} has a hat")
