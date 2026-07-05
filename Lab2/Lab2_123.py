import itertools
def lImplies(p,q):
    return(not p or q);
def lAnd(p,q):
    return p and q;
def lOr( p,q ):
    return p or q;
def lXor(p,q):
    if(p == q):
        return False;
    return True;
def lNot(p):
    return not p;
def lEquipvalent(p,q):
    if (p==q):
        return True;
    return False;
def lLImplies(P,Q):
    return [lImplies(p,q) for p,q in zip (P,Q)];
def lLAnd(P,Q):
    return [lAnd(p,q) for p,q in zip (P,Q)];
def lLOr(P,Q):
    return [lOr(p,q) for p,q in zip (P,Q)];
def lLXor(P,Q):
    return [lXor(p,q) for p,q in xip (P,Q)];
def lLNot (P):
    c=[];
    for i in range (len(P)):
        c.append( not P[i]);
    return c;
def lLEquipvalent(P,Q):
    return [lEquipvalent(p,q) in zip (P,Q)];
def checkEquivalent(P,Q):
    for i in range(len(P)):
        if(P[i] != Q[i]):
            print('Inequivalent')
            return 
    print('Equivalent')
table=list(itertools.product([True,False],repeat =3))
p=[v[0] for v in table]
q=[v[1] for v in table]
r=[v[2] for v in table]
pandq=lLAnd(p, q)
solution1=lLImplies(pandq,r)
table1=list(zip(p,q,r,solution1))
print('p \t|\t q \t|\tr\t|\tp&q->r')
for i in range(len(p)):
	print(*table1[i],sep='\t|\t')
print('\n---------------------------------------------------------\n')
#r->p&q
solution2=lLImplies(r,pandq)
table2=list(zip(p,q,r,solution2))
print('p \t|\t q \t|\tr\t|\tr->p&q')
for i in range(len(p)):
	print(*table2[i],sep='\t|\t')
#Cau 1    
table = list(itertools.product([True,False], repeat = 2))
p = [v[0] for v in table]
q = [v[1] for v in table]
print('Cau 1:')
p_or_q = lLOr(p,q)
p_and_q = lLAnd(p,q)
not_p_or_not_q = lLNot(p_and_q)   
p_or_q_implies_p_and_q_implies_not_p_or_not_q = lLImplies(lLImplies(p_or_q,p_and_q),not_p_or_not_q)
result1 = list(zip(p, q, p_or_q,p_and_q, not_p_or_not_q, p_or_q_implies_p_and_q_implies_not_p_or_not_q))
print('p \t|\tq \t|\tp or q \t|\tp & q \t| not p & not q |\tp or q implies p & q implies not p or not q') 
for i in range(len(p)):
    print(*result1[i], sep = '\t|\t')

#Cau 2
print('\n')
print('Cau 2:')    
table1 = list(itertools.product([True,False], repeat = 3))
p = [v[0] for v in table1]
q = [v[1] for v in table1]
r = [v[2] for v in table1]
not_p_or_q_and_r = lLOr(lLNot(p),lLAnd(q,r))
not_p_or_q_and_r_implies_r = lLImplies(not_p_or_q_and_r,r)
result2 = list(zip(p, q, r, not_p_or_q_and_r, not_p_or_q_and_r_implies_r))
print('p \t|\tq \t|\tr \t|not p or (q&r) | not p or (q & r)->r ')
for i in range(len(q)):
    print(*result2[i], sep = '\t|\t')
 
#Cau 3
table1 = list(itertools.product([True,False], repeat = 3))
p = [v[0] for v in table1]
q = [v[1] for v in table1]
r = [v[2] for v in table1]
print('\n')
print('Cau 3:')
p_implies_q = lLImplies(p,q)
q_implies_r = lLImplies(q,r)
p_implies_q_or_q_implies_r = lLOr(p_implies_q, q_implies_r)
result3 = list(zip(p, q, r, p_implies_q, q_implies_r, p_implies_q_or_q_implies_r))
print('p \t|\tq \t|\tr \t|\tp->q \t|\tq->r \t|  (p->q) or (q->r)')
for i in range(len(p)):
    print(*result3[i], sep = '\t|\t')
 
#Cau 4
print('\n')
print('Cau 4:')
q_and_r = lLAnd(q,r)
p_or_q_and_r = lLOr(p,q_and_r)
p_or_q = lLOr(p,q)
p_or_r = lLOr(p,r)
p_or_q_and_p_or_r = lLAnd(p_or_q, p_or_r)
result = lLEquipvalent(p_or_q_and_r, p_or_q_and_p_or_r)
result4 = list(zip(p, q, r, p_or_q_and_r, p_or_q_and_p_or_r, result))
print('p \t\t| \tq \t\t| \tr \t\t|  p or (q & r) \t|(p or q)&(p or r) \t| p or (q & r) <-> (p or q) & (p or r)')
for i in range(len(p)):
    print(*result4[i], sep = '\t\t|\t')
    
#Cau 5
t = []
for i in range(len(p)):
    t.append(True) 
print('\n')
print('Cau 5:')
p_or_q = lLOr(p,q)
not_r_or_t = lLOr(lLNot(r),t)
result = lLImplies(p_or_q, not_r_or_t)
result5 = list(zip(p, q, r, t, p_or_q, not_r_or_t, result))
print('p \t|\tq \t|\tr \t|\tt \t|       p or q \t|   not r or t \t|\tp or q -> not r or t')
for i in range(len(p)):
    print(*result5[i], sep = '\t|\t')
    
#Cau 6
print('\n')
print('Cau 6:')
p_or_t = lLOr(p,t)
r_implies_t = lLImplies(r,t)
p_or_t_implies_q = lLImplies(p_or_t, q)
result = lLImplies(p_or_t_implies_q, r_implies_t)
result6 = list(zip(p, q, r, t, p_or_t_implies_q, r_implies_t, result))
print('p \t|\tq \t|\tr \t|\tt \t|   p or t -> q |      r -> t \t|\tp or q -> q -> (r -> t)')
for i in range(len(p)):
    print(*result6[i], sep = '\t|\t')
    
#Cau 7
print('\n')
print('Cau 7:')
q_and_r = lLAnd(q, r)
p_or_q_and_r = lLOr(p, q_and_r)
p_or_q = lLOr(p, q)
p_or_r = lLOr(p, r)
t_or_not_t = lLOr(t, lLNot(t))
result = lLEquipvalent(p_or_q_and_r, lLAnd(lLAnd(p_or_q, p_or_r), t_or_not_t))
result7 = list(zip(p, q, r, t, result))
print('p \t|\tq \t|\tr \t|\tt \t| (p or(q & r)) <-> (((p or q) & (p or r)) & (t or not t))')
for i in range(len(q)):
    print(*result7[i], sep = '\t|\t')
