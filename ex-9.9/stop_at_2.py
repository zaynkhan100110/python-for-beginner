

# this file contains how to put hats on seconds sequence "cat"

cats = 100
em_d = {}


for cat in range (1, cats + 1):
  em_d[cat] = False

for cat in range (1, cats + 1):
   if cat % 2 == 0:
     em_d[cat] = not em_d[cat]

for cat, has_hat in em_d.items():
  if has_hat:
    print (f"Cat #{cat} has hat")
