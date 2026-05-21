import random
number = random.randint(1,100)


attempt = 0
max_attempt = 7

while(attempt < max_attempt):
    n = int(input("enter the number: "))
    attempt +=1
    if(n > number):
        print("lower")
    elif(n<number):
        print("higher")
    else:
        print("number found")
        print(" CONGRATULATIONS ")
        break
        
else:
    print("game end")
    print("the number was :",number)





