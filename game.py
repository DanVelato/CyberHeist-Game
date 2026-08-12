import random

def start_game():
    print("==Welcome to CyberHeist v1.0==")
    print("Objective: Bypass the mainframe firewall.")

    # Generate a random 3-digit passcode for the user to hack
    secret_code = str(random.randint(100, 999)) ##This would pick a random secret number that could range from 100-999
    attempts = 3

    while attempts > 0:
        User_guess = input(f"\n[Attempts left: {attempts}] Enter 3-digit bypass key: ")
        
        if User_guess == secret_code:
            print("\n[SUCCESS] Mainframe breached! Access granted.")
            return
        else:
            attempts -= 1
            print("[ERROR] Access denied. Firewall footprint detected.")

            if int(User_guess) > int(secret_code):
                print(f"\n Signal Too Strong, try a lower frequency value")
            else: 
                print(f"\n Signal Too Weak, try a higher frequency value")
    
    print(f"\n[GAME OVER] System locked down. The correct key was {secret_code}.")

start_game()


##Velato's Diary: 
#Basically what's going on is, we defined a function called "start game" and in that function, we have a system where it generates a random 3 digit code
#using random.randint(a,b) for the user to guess with a set attempt value meaning the user has finite tries. We follow up with a while loop where as long as
#the value of attempts(3) is larger than 0 the loop doesn't end. So we start with giving the user a chance to input an answer by using the input() function 
#where the user's guess would be assigned to a variable named "User_guess". Then we check by using an if function such as if the User_guess equals to the 
#secret_code, then print "success" else minus 1 from the attempt value meaning the user now has 2 attempts instead of 3 if he fails that is. When the number of
#attempts is not larget than 0, then the while loop ends and the final print message is shown.


