"""
VARIABLE RULES:
  - Variables names are case sensitive(name and NAME are different variables)
  - Must start with a letter or an underscore.
  - Can have numbers but not start with one.
"""

#x=1 #int
#y=1.5 #float
#name="Riya" #String
#is_cool=True #bool

#Multiple assignment
x,y,name= 1,1.5,"Riya"
a=x+y
print(name,a)
print(type(x))
print(type(y))
print(type(a))
print(type(name))
x=str(x)
y=int(y)
z=float(y)
print(type(z),z)