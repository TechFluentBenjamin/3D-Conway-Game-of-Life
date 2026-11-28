


import os
import platform
import subprocess
import sys


def display_main_menu():
    print("\n1. Read me")  # a print statement. No one gets credit.
    print("2. Select Your Own Game")  #user choice game
    print("3. Random Choice Game")  # random game
 #   print("4. Clean Data")  
 #   print("5. Summary Stats")  
 #   print("6. Group Data") 
 #   print("7. Generate Charts")  
 #   print("8. View Report")  
    print("9. Quit program") 

def display_viz_submenu():
    PASS



def handle_readme():
    print("print statement goes here")

def handle_select_game(): 
    #game information goes here
    PASS

def handle_choose_game():
    subprocess.run([sys.executable, "game.py"])

def main():
    running = True
    while running:
        display_main_menu()
        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            handle_readme()
        elif choice == "2":
            handle_select_game()
        elif choice == "3":
            handle_choose_game()
#        elif choice == "4":
#            handle_clean()
#        elif choice == "5":
#            handle_summary()
#        elif choice == "6":
#            handle_group()
#        elif choice == "7":
#            handle_chart()
#        elif choice == "8":
#            handle_report()
        elif choice == "9":
            print("\nExiting program. Goodbye!")
            running = False
        else:
            print("\nInvalid option. Please choose a number between 1 and 7.")

    # Let's exit the program with a status code of 0 to indicate successful termination.
    # I was complained once for using break to end a while loop, so now I'm using a boolean variable to control the loop and then exiting with sys.exit(0) to indicate successful termination.
    sys.exit(0)


if __name__ == "__main__":
    main()
