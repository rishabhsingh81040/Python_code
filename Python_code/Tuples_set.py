# A Tuples is a collection which is ordered and unchangable. A llows duplicate members

# Create tuple
fruits=('Apple', 'Orange', 'Grapes','Pears',)    # Last , is important
fruits2=('Apple', 'Orange', 'Grapes','Pears', 'papaya',)

# Get value
print(fruits[1]) 

# Can't change
#fruits[3]='banana'
print(fruits2)
#delete 
#del fruits2

#length
print(len(fruits))

print(fruits)

# A Set is a collection which is unordered and unindexed. No duplicate members

# Create a set
fruits_set={'Apple', 'Orange', 'Grapes','Pears'}

# Check if in set
print('Apple' in fruits_set)

#Add to set
fruits_set.add('Grape')

#Remove from set
fruits_set.remove('Grape')

#Clear set
#fruits_set.clear()

#Delete set
#del fruits_set

print(fruits_set)