import random

def start_game():
    # Minor adjustment: Upgraded version number to show your progress!
    print("=== WELCOME TO CYBERHEIST v3.1 ===")
    print("Objective: Bypass the mainframe firewall.")
    
    secret_code = str(random.randint(100, 999))
    attempts = 5
    
    inventory = ["decryption_key", "brute_force_chip"]
    print("Scanning kit... Available tools:", inventory)
    
    while attempts > 0:
        print(f"\n[Attempts left: {attempts}]")
        if len(inventory) > 0:
            print("💡 You have tools in your inventory... Type 'inventory' to view them.")
            
        guess = input("Enter 3-digit bypass key or command: ").strip().lower()

        # FIX 1: Changed to lowercase 'inventory' to match input sanitization
        if guess == "inventory":
            print(f"\n🎒 Current Inventory Layout: {inventory}")
            continue # Allows checking inventory without losing a turn or checking as a guess
        
        if guess == "decrypt":
            if "decryption_key" in inventory:
                inventory.remove("decryption_key")
                if int(secret_code) % 2 == 0:
                    print("\n[TOOL OUTPUT] Firewall analysis: Passcode is EVEN.")
                else:
                    print("\n[TOOL OUTPUT] Firewall analysis: Passcode is ODD.")
                continue 
            else:
                print("\n[ERROR] Decryption tool already expended.")
                continue

        # FIX 2 & 3: Rebuilt the brute-force generation block cleanly
        if guess == "brute":
            if "brute_force_chip" in inventory:
                inventory.remove("brute_force_chip") 

                # Generate a starting fake number
                brute_number = str(random.randint(100, 999))
                
                # Keep rerolling if we accidentally guess the actual winning code
                while brute_number == secret_code:
                    brute_number = str(random.randint(100, 999))
                
                print(f"\n[TOOL OUTPUT] Brute forcing... Eliminated incorrect key: {brute_number}")
                continue # Use continue instead of return so the game keeps loop cycling!
            else:
                print("\n[ERROR] Brute force chip already expended.")
                continue

        # Standard guessing logic
        if guess == secret_code:
            print("\n[SUCCESS] Mainframe breached! Access granted.")
            return
        else:
            attempts -= 1
            if not guess.isdigit() or len(guess) != 3:
                print("[ERROR] Invalid transmission format.")
                continue
                
            if int(guess) < int(secret_code):
                print("[HINT] Signal too weak. Try a HIGHER frequency value.")
            else:
                print("[HINT] Signal overloaded. Try a LOWER frequency value.")
            
    print(f"\n[GAME OVER] System locked down. The correct key was {secret_code}.")

start_game()
