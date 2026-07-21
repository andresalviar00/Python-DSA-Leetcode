




'''


O(n^2)

'''


def print_items(n):
    for i in range(n):
        for j in range(n):
            print(i,j)

print_items(10 )

# our number of operations result to 100, due to comparing each pair of items with every other number