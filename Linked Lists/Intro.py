'''
 
 
 
 CREATING A LINKED LIST THROUGH A CLASS
 
 

'''

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

# Create the Nodes:

a = Node(10)
b = Node(20)
c = Node(30)

# Link the nodes to each other:
a.next = b
b.next = c

head = a

'''
visualization:
head
  |
  v
10 -> 20 -> 30 -> None
'''
