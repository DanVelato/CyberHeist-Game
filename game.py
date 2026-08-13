import random

def start_game():
    print("=== WELCOME TO CYBERHEIST v3.0 ===")
    print("Objective: Bypass the mainframe firewall.")
    
    secret_code = str(random.randint(100, 999))
    attempts = 5
    
    # NEW FEATURE: Inventory list holding starting items
    inventory = ["decryption_key"]
    
    print("Scanning kit... Available tools:", inventory)
    
    while attempts > 0:
        print(f"\n[Attempts left: {attempts}]")
        if "decryption_key" in inventory:
            print("💡 Type 'decrypt' to use your inventory tool.")
            
        guess = input("Enter 3-digit bypass key or command: ").strip().lower()
        
        # Check if the player wants to use their item
        if guess == "decrypt":
            if "decryption_key" in inventory:
                inventory.remove("decryption_key") # Consume the item
                
                # Check if secret passcode is odd or even
                if int(secret_code) % 2 == 0:
                    print("\n[TOOL OUTPUT] Firewall analysis: Passcode is EVEN.")
                else:
                    print("\n[TOOL OUTPUT] Firewall analysis: Passcode is ODD.")
                continue # Skip the rest of the loop, do not lose an attempt
            else:
                print("\n[ERROR] Decryption tool already expended.")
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
