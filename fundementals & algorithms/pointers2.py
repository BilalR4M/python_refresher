"""Dictonories are mutable so changing values of dictionary pointing to another dictonary a single memory block is used and both are updated."""
dict1 = {
    'value': 11
}

dict2 = dict1

print("Before value is updated.")
print("dict1 =", dict1)
print("dict2 =", dict2)

print("\ndict1 points to:", id(dict1))
print("dict2 points to:", id(dict2))


dict2['value'] = 22

print("Before value is updated.")
print("dict1 =", dict1)
print("dict2 =", dict2)

print("\ndict1 points to:", id(dict1))
print("dict2 points to:", id(dict2))


