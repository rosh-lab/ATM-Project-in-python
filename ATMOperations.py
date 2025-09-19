#ATMOperations.py
bal=500.00 #Global variables
def deposit():
    damt=float(input("Enter the Deposit Amount:"))#Implicitly raise ValueError in the case of alnums,strs and symbols
    if(damt<=0):
        raise DepositError

