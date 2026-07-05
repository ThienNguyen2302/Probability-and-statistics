import itertools

def lImplies(p,q):
    if p:
        return q
    else:
        return True
     
def lAnd(p,q):
    return (p and q)
    
def lOr(p,q):
    return (p or q)
   
def lXor(p,q):
    if(p == q):
        return False
    else:
        return True
 
def lNot(p):
    return not(p)
        
def lLImplies(P,Q):
    return [lImplies(p,q) for p,q in zip(P,Q)]
    
def lLAnd(P,Q):
    return [lAnd(p,q) for p,q in zip(P,Q)]
    
def lLOr(P,Q):
    return [lOr(p,q) for p,q in zip(P,Q)]
   
def lLXor(P,Q):
    return [lXor(p,q) for p,q in zip(P,Q)]
   
def lLNot(P):
    return [lNot(p) for p in P]
 
def checkEquivalent(P,Q):
    for i in range(len(P)):
        if(P[i] != Q[i]):
            print('Inequivalent')
            return 
    print('Equivalent')
#Cau 1
table1 = list(itertools.product([True, False], repeat = 2))   
p = [v[0] for v in table1]
q = [v[1] for v in table1]
print('Cau 1:')
print('Check: P = p; Q = ~(~p)')
P = p
Q = lLNot(lLNot(p))
checkEquivalent(P, Q)
    
#Cau 2
print('\n')
print('Cau 2:')
print('Check: P = ~(~q or p) & (q or p); Q = q')
P = lLAnd(lLNot(lLAnd(lLNot(q),p)), lLOr(q,p))
Q = q
checkEquivalent(P, Q)

    
#Cau 3
print('\n')
print('Cau 3:')
print('Check: P = ~(p or q); Q = ~p or ~q')
P = lLNot(lLOr(p,q))
Q = lLOr(lLNot(p), lLNot(q))  
checkEquivalent(P, Q)

    
#Cau 4
print('\n')
print('Cau 4:')
print('Check: P = (p or q) -> r; Q = (p -> r) & (q -> r)')
table2 = list(itertools.product([True,False], repeat = 3))
p1 = [v[0] for v in table2]
q1 = [v[1] for v in table2]
r1 = [v[2] for v in table2]
P = lLImplies(lLOr(p1,q1), r1)
Q = lLAnd(lLImplies(p1, r1), lLImplies(q1, r1))
checkEquivalent(P, Q)
 
#Cau 5
print('\n')
print('Cau 5:')
print('Check: P = ~(p & q); Q = (~p & ~q)')
P = lLNot(lLAnd(p, q))
Q = lLAnd(lLNot(p), lLNot(q))
checkEquivalent(P, Q)

#Cau 6
print('\n')
print('Cau 6:')
print('Check: P = (p or ~q) -> ~p; Q = (p or ~q) -> ~p')
P = lLImplies(lLOr(p, lLNot(q)), lLNot(p))
Q = lLImplies(lLOr(p, lLNot(q)), lLNot(p))
checkEquivalent(P, Q)
    
#Cau 7
print('\n')
print('Cau 7:')
print('Check: P = ~(p or q); Q = (~p & ~q)')
P = lLNot(lLOr(p,q))
Q = lLAnd(lLNot(p), lLNot(q))
checkEquivalent(P, Q)
    