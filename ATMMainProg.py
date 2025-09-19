#ATMMainprog.py<--------Main program
from ATMMenu import menu
import sys
while (True):
    menu()
    try:
        ch=int(input("Enter your choice:"))
        match(ch):
            case 1: pass
            case 2: pass
            case 3: pass
            case 4:
                print("Thanks for using this program")
                sys.exit()
            case _:
                print("your selection of operations is wrong ...-----try again")
    except ValueError:
        print("Don't enter alnums,str,symbols and floats as choice")