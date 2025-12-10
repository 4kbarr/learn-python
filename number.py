import random

a = 10  # int
b = 20.5  # float
c = 1j  # complex

print(a, b, c)
print(type(c))  # get the variable types


# int
ia = -3255522
ib = 35656222554887711

print(type(ia))

# float
fa = 35e3
fb = 12e4
fc = -87.7e100

print(fa, fb, fc)

# complex for imaginary number
ca = 3 + 5j
print(ca)

# convert into another data type
cva = 18
cvb = 12.56
cvc = 1j


print(complex(cvb))  # convet float to complex
print(int(cvb))

# print random number from 1 to 100
print(random.randrange(1, 100))
