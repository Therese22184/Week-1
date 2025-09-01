#Author's name is Therese Burns

import math

def maturity(time, temp, ratio):
    x=23.7*(time**3)+(temp/273)+math.log(ratio) #gives x the value computed by the equation
    print('maturity is',x)

maturity(10,5,10)


