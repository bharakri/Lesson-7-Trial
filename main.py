a = [1, 2, 3, 4, 5]
b = [1, 2, 3, 4, 5]

print(id(a))
print(id(b))
print(a is b)

a = 72
b = 72

print(id(a))
print(id(b))
print(a is b)

a1 = "hello"
b2 = "hello"

print(id(a1))
print(id(b2))
print(a1 is b2)