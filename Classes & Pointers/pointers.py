'''







'''

# We create a dictionary to make an examnple of how pointers work

dict1 = {
    'value': 11
}

dict2 = dict1

print("Before value is upfated:")
print("dict1 =", dict1)
print("dict2 =", dict2)

print("\ndict1 points to:", id(dict1))
print("dict2 points to:", id(dict2))

# running this will display the area in memory that dict 1 and 2 point at.
# notice how they both point to the same address and memory.
# pointers a
