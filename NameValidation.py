#NmaeValidation.py<----File name and module name
from Names import InvalidNameError,ZeroLengthNameError
def validation(name):
    if (len(name)==0):
        raise ZeroLengthNameError
    else:
        words=name.split()
        res=False
        for word in words:
            if(not word.isalpha()):
                res=True
                break
        if(res):
            raise InvalidNameError
        else:
              return("{} is valid name".format(name ))