#Strings in python are surrounded by either single or double quotation marks.
name="Chhavi"
x=12
#concatenate
#print('Hello,my name is ',name, 'my favourite number is ',x)
#String formatting

#Arguments by position
#print('Hello,my name is {name} my favourite number is {x}'.format(name=name, x=x))

#F-Strings(3.6+)
#print(f'Hello,my name is {name}')

#String Method
s='Hello World'

#Capatilize string
print(s.capitalize()) #keeps first letter capital of a sentence
 
#Uppercase
print(s.upper())  #keeps all letter in uppercase

#lower
print(s.lower()) #all letter in lower case

#Swap case
print(s.swapcase()) #turns upper case intomlower and vice-versa

#Get length
print(len(s))

#Replace
print(s.replace('World','everyone')) #output-Hello everyone

#count
sub='h'
print(s.count(sub))

#Starts with
print(s.startswith('hello'))

#end with
print(s.endswith('d'))

#Splits into list
print(s.split())

#find position
print(s.find('r'))  # return index ---- output-> 8

# is all 
p='helloworld'
print(s.isalnum()) #False because of space
print(p.isalnum()) #true

# is all alphabetic
print(s.isalpha()) #False because of space
print(p.isalpha()) #true

# is all numeric
print(s.isnumeric())

