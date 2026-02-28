#Python has functions for creating, reading, updating, and deleting files.

#Open a files
myFiles=open('myfile.txt','w')

#Get some info
print('Name:', myFiles.name)
print('Is_closed: ', myFiles.closed)
print('Opening mode:', myFiles.mode)


#Write to file
myFiles.write('I love Python')
myFiles.write(' and JavaScript')
myFiles.close()

#Append to file
myFiles= open('myfile.txt','a')
myFiles.write(' and also like C')
myFiles.close()

#Read fro file
myFiles= open('myfile.txt','r+')
text = myFiles.read(100)
print(text)