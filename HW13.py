#Author's name is Therese Burns

import math

def circle_area(radius):
    return(math.pi*radius**2) #calculates and returnsb the area of our circle

def square_area(height):
    return(height**2) #calculates and returns the area of our square

def combined(height,radius):
    x= circle_area(radius)
    y= square_area(height)
    print('the area between these shapes is',y-x) #uses the areas of both shapes to find the area between them

combined(10,2)

