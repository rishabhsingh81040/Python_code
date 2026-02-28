# A for loop is used for iterating over a squence (that is either a list, a tuple, a dictionary, a set, or a string).

people =['Riya', 'Jiya', 'Priya', 'Akash']

#Simple  for loop
for person in people:
    print(f'Current Person:{person}')

#Break
for person in people:
    if person=='Priya':  
        break     
    print(f'Current Person:{person}')

#Continue
for person in people:
    if person=='Priya':  
        continue     
    print(f'Current Person:{person}')

# range
for i in range(len(people)):
    print(people[i])

for i in range(0,11):
    print(f'Numbers: {i}')

# while loop execute a set of statements as long as condition is true.

count=0
while count<=10:
    print(f'Count:{count}')
    count+=1