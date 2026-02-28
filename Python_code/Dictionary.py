# A Dictionary is a collection which is unordered, changable, and indexed. No duplicate numbers


# Create a dict
person={
    'first_name':'Chhavi',
    'last_name':'Singh'
}

# Get value
print(person['first_name'])
print(person.get('last_name'))

#Add key/value
person['phone']='99999-99999'

# Get dict keys
print(person.keys())

#Get dict value
print(person.items())

#Copy dict
person2=person.copy()
person2['city']='Delhi'

#Remove item
del(person['phone'])

#remove by pop
#person.pop('phone')

#clear
person.clear()

# GEt length
print(len(person2))
 
#List of dict
people=[
    {'name':'Ayush','age':18},
    {'name':'Bhoomi','age':20}
]
print(people[1]['name'])
