#MulTableDemo.py<---------Main program
from MulTable import table
from MulExcept import ZeroError,NegNumError
while(True):
    try:
        n=int(input("Enter a number for generating Mul Table:"))
        table(n)#Function call ....gives results and exception
    except ValueError:
        print("\tDon't enter alnums,str ,symbols and float values")
    except ZeroError:
        print("\tDon't enter zero for Mul table")
    except NegNumError:
        print("\tDon't enter negative number for Mul table")
    except:
        print("\tOops something went wrong")
    else:
        print("Thanks for using this program")
        break


