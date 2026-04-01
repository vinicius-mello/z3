from z3 import *

# d[0], d[1], d[2] are the three digits of the password
d = [ Int('d1'), Int('d2'), Int('d3') ]

s = Solver()

# Each digit is between 0 and 9
for i in range(len(d)):
    s.add(d[i]>=0,d[i]<=9)

# At least one of the digits x, y, z is correct and well placed
def one_number_correct_and_well_placed(x,y,z):
    return Or(
        x==d[0], y==d[1], z==d[2]
    )

# At least one of the digits x, y, z is correct but wrong placed
def one_number_correct_but_wrong_placed(x,y,z):
    return Or(
        And(x!=d[0],Or(x==d[1], x==d[2])),
        And(y!=d[1],Or(y==d[0], y==d[2])),
        And(z!=d[2],Or(z==d[0], z==d[1]))
    )

# At least two of the digits x, y, z are correct but wrong placed
def two_numbers_correct_but_wrong_placed(x,y,z):
    return Or(
        And(x!=d[0], y!=d[1], Or(x==d[1], x==d[2]), Or(y==d[0], y==d[2])),
        And(x!=d[0], z!=d[2], Or(x==d[1], x==d[2]), Or(z==d[0], z==d[1])),
        And(y!=d[1], z!=d[2], Or(y==d[0], y==d[2]), Or(z==d[0], z==d[1]))
    )

# None of the digits x, y, z is correct
def nothing_is_correct(x,y,z):
    return And(
        x!=d[0], x!=d[1], x!=d[2],
        y!=d[0], y!=d[1], y!=d[2],
        z!=d[0], z!=d[1], z!=d[2]
    )


s.add(one_number_correct_and_well_placed(3,6,8))
s.add(nothing_is_correct(3,8,7))
s.add(one_number_correct_but_wrong_placed(2,7,6))
s.add(two_numbers_correct_but_wrong_placed(4,7,1))

c = s.check()
if c == sat:
    print("sat")
    print(s.model())
else:    print("unsat")    

