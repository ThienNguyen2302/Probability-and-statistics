import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import string
def toLoE(A):
    rA, cA = A.shape
    B=list(string.ascii_uppercase)
    C=B[0:rA]
    D=[]
    for i in range(0,rA):
        for j in range (0,cA):
            if(A[i,j]!=0):
                F=[C[i],C[j],A[i,j]]
                D.append(F)
    return D
A=np.array([[0,0,3,0,1],[0,0,5,3,0],[0,0,0,1,0],[0,0,0,0,2],[0,0,0,0,0]])
print(toLoE(A))