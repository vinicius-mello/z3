from z3 import *

# A: "Alberto está no grupo de cantores"
# B: "Bernardo está no grupo de cantores"
# C: "Carlos está no grupo de cantores"
# D: "Daniel está no grupo de cantores"
# E: "Eduardo está no grupo de cantores"
# F: "Fernando está no grupo de cantores"
# G: "Gustavo está no grupo de cantores"
# H: "Heitor está no grupo de cantores"
A,B,C,D,E,F,G,H = Bools('A B C D E F G H')


s = Solver()

s.add(Implies(Not(H),E)) # Se Heitor não está no grupo de cantores, então Eduardo está no grupo de cantores
s.add(Implies(D,F)) # Se Daniel está no grupo de cantores, então Fernando está no grupo de cantores
s.add(Implies(D,C)) # Se Daniel está no grupo de cantores, então Carlos está no grupo de cantores
s.add(Implies(D,A)) # Se Daniel está no grupo de cantores, então Alberto está no grupo de cantores
s.add(Implies(G,Not(E))) # Se Gustavo está no grupo de cantores, então Eduardo não está no grupo de cantores
s.add(Implies(A,B)) # Se Alberto está no grupo de cantores, então Bernardo está no grupo de cantores
s.add(Implies(A,F)) # Se Alberto está no grupo de cantores, então Fernando está no grupo de cantores
s.add(Implies(A,G)) # Se Alberto está no grupo de cantores, então Gustavo está no grupo de cantores

# É possível que Gustavo não esteja, mas que Carlos e Fernando estejam no grupo de cantores?  
s.add(Not(G))
s.add(And(C,F))

c = s.check()
if c == sat:
    print("sat")
    print(s.model())
else:    print("unsat")

