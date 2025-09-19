#program obatining the division of two numbers
#DivisionDemo.py
from Division import divop
from HYD import DivisionByZeroError
try:
   a=int(input("Enter first value: "))
   b=int(input("Enter second value: "))
   res=divop(a,b)#Function call gives exception or result
except DivisionByZeroError:
    print("\t Don't enter zero for denominator")
except ValueError:
    print("\t Don't enter alnums,strs and symbols\t")
else:
    print("Div({},{]) = {}".format(a,b,res))
finally:
    print("I am from finally block")
    print("program execution completed")
#phase3...We develop a specific program and handling the exception if it occurs
#otherwise we displayed result

