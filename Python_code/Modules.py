#A module is basically a file that containing a set of functions to include in your applications. There are core python modules, modules you can install using the pip package manager(including Django) as well as custom modules.

#import module

#Core modules
 
#import datetime
#today= datetime.date.today()

#    or
from datetime import date
import time
today= date.today()
timestamp = time.time()
print(timestamp)


#Pip module
from camelcase import CamelCase

#Import custom modules
import validator
from validator import validate_email
email='test#test.com'
if validate_email(email):
    print('Email is valid')
else:
    print('Email is not valid')

c = CamelCase()
print(c.hump('hello there world'))