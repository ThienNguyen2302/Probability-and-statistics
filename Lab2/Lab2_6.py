import itertools

def lImplies(p,q):
    if p:
        return q
    else:
        return True
        
def lLImplies(P,Q):
    return [lImplies(p,q) for p,q in zip(P,Q)]

def lNot(p):
    return not(p)
    
def lLNot(P):
    return [lNot(p) for p in P]
      
def lOr(p,q):
    return (p or q)
    
def lLOr(P,Q):
    return [lOr(p,q) for p,q in zip(P,Q)]
       
def checkValid1(premise1, premise2, premise3, conclusion):
    for i in range(len(premise1)):
        if(premise1[i] and premise2[i] and premise3[i]):
            if(conclusion[i] == False):
                print('Invalid')
                return 0
    print('Valid')
    return 1
    
def checkValid2(premise1, premise2, premise3, premise4, conclusion):
    for i in range(len(premise1)):
        if(premise1[i] and premise2[i] and premise3[i] and premise4[i]):
            if(conclusion[i] == False):
                print('Invalid')
                return 0
    print('Valid')
    return 1
  
table = list(itertools.product([True, False], repeat = 4))
p = [v[0] for v in table]
q = [v[1] for v in table]
r = [v[2] for v in table]
s = [v[3] for v in table]
t = []
for i in range(len(p)):
    t.append(True)
  
print('a) Check Argument:')
print('Premise 1:   p -> r')
print('Premise 2: ~p -> q')
print('Premise 3:   q -> s')
print('Conclusion:~r -> s')
premise1 = lLImplies(p, r)
premise2 = lLImplies(lLNot(p), q)
premise3 = lLImplies(q, s)
conclusion = lLImplies(lLNot(r), s)
checkValid1(premise1, premise2, premise3, conclusion)

print('\nb) Check Argument:')
print('Premise 1: p -> (q -> r)')
print('Premise 2: p or s')
print('Premise 3: t -> q')
print('Premise 4: ~s')
print('Conclusion: ~r -> ~t')
premise1 = lLImplies(p, lLImplies(q, r))
premise2 = lLOr(p, s)
premise3 = lLImplies(t, q)
premise4 = lLNot(s)
conclusion = lLImplies(lLNot(r) , lLNot(t))
checkValid2(premise1, premise2, premise3, premise4, conclusion)

print('\nc) Check Argument:')
print('Premise 1: p -> q')
print('Premise 2: ~r or s')
print('Premise 3: p or r')
print('Conclusion: ~q -> s')
premise1 = lLImplies(p,q)
premise2 = lLOr(lLNot(r), s)
premise3 = lLOr(p, r)
conclusion = lLImplies(lLNot(q), s)
checkValid1(premise1, premise2, premise3, conclusion)

print('\nd) Check Argument:')
print('Premise 1: p')
print('Premise 2: p -> r')
print('Premise 3: p -> (q or ~r)')
print('Premise 4: ~q or ~s')
print('Conclusion: s')
premise1 = p
premise2 = lLImplies(p, r)
premise3 = lLImplies(p, lLOr(q, lLNot(r)))
premise4 = lLOr(lLNot(q), lLNot(s))
conclusion = s
checkValid2(premise1, premise2, premise3, premise4, conclusion)



    
