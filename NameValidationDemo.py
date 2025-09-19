#NameValidationDemo.py
from NameValidation import validation
from Names import InvalidNameError,ZeroLengthNameError
while(True):
    try:
        name=input("Enter name/Place/Product:")
        res=validation(name)
    except ZeroLengthNameError:
        print("\tInvalid input-----enter yourname/place/product")
    except InvalidNameError:
        print("\t{} is invalid name.....try again".format(name))
    else:
        print(res)
        break
