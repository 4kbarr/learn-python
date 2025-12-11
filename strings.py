a = "hello python"
z = "Lorem ipsum dolor sit amet, en quelia vaverde los nicha"
print(a)

print('Lorem "ipsum" dolor sit amet')  # use quote inside quote

"""
this is multi line comment
another line
"""
# strings are array
print(a[4])  # get value number 4 from "lorem" start to 0

# looping in strings
for b in "banana":
    print(b)

# get the length of the string with len()
print(len(a))

# search some words with in function -> may return boolean
print("vaverde" in z)
# we can combine it with if else statement
if "los" in z:
    print("there's 'los' words in variable z")
else:
    print("no words matching")

if "hello" not in z:
    print("No word match 'hello' in z")
else:
    print("its there")

# format string
age = 20
name = "Jonathan"
print(f"Hello my name is {name}, and i am {age} years old")

price = 150
print(f"The price is {price:.2f} $")
print(f"the price after discount is {price - 15:.2f} $")
