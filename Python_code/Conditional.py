# If/Else condition are used to decide to do something being true or false

x=10
y=20

#Comparison Operators (==,<,>,<=,>=,!=) -Used to compare values

#Simple if
#if x>y:
#    print(f'{x} is greater')

# if - else
#if x>y:
#    print(f'{x} is greater')
#else:
#   print(f'{y} is greater')

# elif
#if x>y:
#    print(f'{x} is greater')
#elif  x==y:
#    print(f'{x} is equal to {y}')
#else:
#    print(f'{y} is greater')

#Nested  if
#if x>2:
#    if x<=10:
#        print(f'{x} is greater than 2 and less than or equal to 10')

# Logical operators (and, or, not) - Used to combine conditional statements

if x>2 and x<=10:      #and
    print(f'{x} is greater than 2 and less than or equal to 10')

if x>2 or x<=70:      #or
    print(f'{x} is greater than 2 or less than or equal to 70')

if not(x==y):        #not
    print(f'{x} is not equal to {y}')

#Membership operators (not, not in) - Membership operators are used to test if a sequence is presented in an object.

numbers=[1,2,3,4,5,10]

#in
if x in numbers:
    print(x in numbers)

#not in
if y not in numbers:
    print(y not in numbers)

#Identify Operators (is, is not) - Compare the objects , not if they are equal, but if they are actually the same objects, with same location

a=20
b=20
#is 
if a is b:
    print('a is b')

#is not
if a is not x:
    print('a is not x')
