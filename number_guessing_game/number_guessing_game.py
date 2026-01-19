import random
secret_no = random.randint(1,100)
count = 0

while True:
    
    guess = int(input("Guess the no:"))
    count+=1
    
    if guess<secret_no:
        print("Too low")
        
    elif guess>secret_no:
        print("Too high")
        
    else:
        print(guess,"is the secret no.")
        print("No of attempts taken ",count)
        break

