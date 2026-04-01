from z3 import *

# L1: "The lamp is on"
# L2: "The lamp is on" 
# etc. (7 statements in total)
L1, L2, L3, L4, L5, L6, L7 = Bools('L1 L2 L3 L4 L5 L6 L7')


s = Solver()

s.add(Implies(Not(L2),L1)) # If L2 is off, then L1 is on
s.add(Implies(L4,L3)) # If L4 is on, then L3 is on
s.add(Implies(L5,L1)) # If L5 is on, then L1 is on
s.add(Implies(L5,L4)) # If L5 is on, then L4 is on
s.add(Implies(Not(L6),Not(L2))) # If L6 is off, then L2 is off
s.add(Implies(L7,Not(L6))) # If L7 is on, then L6 is off


# É possível que a L7 e L4 estejam acesas?
s.add(L7)
s.add(L4)

c = s.check()
if c == sat:
    print("sat")
    print(s.model())
else:    print("unsat")

