#program obatining the division of two numbers
#DivisionDemoalternate.py
from Division import divop
from HYD import DivisionByZeroError
while(True):
    try:
        a=int(input("Enter first value: "))
        b=int(input("Enter second value: "))
        try:
           res=divop(a,b)#Function call gives exception or result
        except DivisionByZeroError:
            print("\t Don't enter zero for denominator")
        else:
            print("Div({},{}) = {}".format(a,b,res))
            break
        # finally:
        #     print("I am from finally inner try--- block")
        #     print("program execution completed")
    except ValueError:
        print("Don't enter alnums,strs and symbols")
    # finally:
    #     print("I am from finally outer try--- block")
    #     print("program execution completed")


        #phase3...We develop a specific program and handling the exception if it occurs
        #otherwise we displayed result
