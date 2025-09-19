#program for calculating division of two numbers
#here two numbers are coming from different program
#Division.py<-----File name and module name
from HYD import DivisionByZeroError
def divop(a,b):
    if(b==0):
        raise DivisionByZeroError
    else:
        return (a/b)
#Phase2:We develop business logic(problem solving logic)
#and we hit exception if possible in the case of wrong input
#We give output in the case of valid input



