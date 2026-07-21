





'''



'''

class Cookie:
    def __init__(self, color):
        self.color = color

    def get_color(self):        # We use a getter to return the color of a particular cookie that we are calling it on
        return self.color

    def set_color(self, color): # we use a setter to set or change the color of a particular cookie that we are calling it on
        self.color = color

cookie_one = Cookie('green')
cookie_two = Cookie('blue')

print('Cookie 1 is: ', cookie_one.get_color())
print('Cookie 2 is: ', cookie_two.get_color())

cookie_one.set_color('red') #this is how we change a variable using the setter

print('Cookie 1 is now: ', cookie_one.get_color())