import random

rn = random.randint(1,100)
print(rn)

while True:
  num = input("Enter a number: or Quit(Q) : ")
  if(num == "Q"):
    break
  num = int(num)

  if(rn > num) :
    print("Enter a greater number")
    
  elif(num > rn):
    print("Enter a smaller number")
    
  else:
    print("Congratulations, you won!")
    break

print("------------Game over----------")