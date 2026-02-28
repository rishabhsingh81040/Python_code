#list is a collection which is ordered and changable. Allows duplicate numbers.

#Create list
numbers=[1,2,3,4]
fruits=['Apple', 'Orange', 'Grapes','Pears']
#Use a constructor
#numbers2=list((1,2,3,4,5))

#Get a value
print(fruits[1])

#length
print(len(fruits))

#append
fruits.append("Mangoes")
print(fruits)

# Remove from list
fruits.remove('Grapes')

# Insert into position
fruits.insert(2,'Papaya')
print(fruits)
# Change value
fruits[0]='Banana'
print(fruits)
#REmove with pop
fruits.pop(2)

# Reverse
fruits.reverse()

# Sort list
fruits.sort()
 
#Reverse sort
fruits.sort(reverse=True)

print(fruits)
lst=list((input("Enter the no.")))
print(lst)