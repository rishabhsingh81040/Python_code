#A function  is a block of code which only runs when only runs when it is called. In Python, we do not use curly brackets, we use identation with tabs or spaces.


# Create function
def sayHello(name='Akash'):  #for default :Akash
    print(f'Hello {name}')

#Return values

def getSum(num1,num2):
    total=num1+num2
    return total
sayHello('Parul')
print(getSum(2,4))


# A Lambda function is a small function.
# A lambda function can take any number of arguments, but can only have one expression. Very simila toJS arrow functions.

#
getSum= lambda num1,num2:num1+num2

print(getSum(10,3))