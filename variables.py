# variables who declarated outside function is global variable
# can be use inside and outside function

x = 12
y = int(5)

# variables are case sensitive
Y = 26

# variable can assign together (if same type)
xa, xb, xc = "orange", "banana", "lemon"

myList = "Lemon", "Cinnamon", "Cherry"
xyz = myList
print(xyz)

# string can use single quote ('')
a = str("ini aku")
z = "hello my name is Yuu"

print(x)
print(Y)
# get the type of variable z
print(type(z))


print(xa, xb, xc)

# test global variable
buah = "Jeruk"


def myFunc():
    global buah  # if we print the variable before changes the value, will be error
    buah = "Lemon"


myFunc()

print(buah)
