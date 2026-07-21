

'''

DROP CONSTANTS:
A WAY TO SIMPLIFY Big O notation.


'''



# example
# this runs n + n times = O(2n) = O(n). our constant 2 is dropped 
def print_items(n):
    for i in range(n):
        print(i)

    for j in range(n):
        print(j)

print_items(10)