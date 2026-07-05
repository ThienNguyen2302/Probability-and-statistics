import numpy as np
A = np.array([[1,2],[3,4]])
B = np.array([[2,0],[1,2]])
A2 = np.array([[1,4,6,10],[2,7,5,3]])
B2 = np.array([[1,4,6],[2,7,5],[9,0,11],[3,1,0]])

def mPlus(A, B):
    rA, cA = A.shape
    rB, cB = B.shape
    if rA!=rB or cA!=cB:
        return -1 
    
    C = np.zeros((rA, cA))
    for i in range(0,rA):
        for j in range(0, cA):
            C[i,j] = A[i,j] + B[i,j]
    return C

def mMinus(A,B):
	rA, cA = A.shape
	rB, cB = B.shape
	if(rA!=rB or cA!=cB):
	    return -1;
	C = np.zeros((rA, cA))
	for i in range(0,rA):
	    for j in range(0,cA):
	        C[i,j]=A[i,j]-B[i,j]
	return C
def mMultiply(A,B):
    rA, cA = A.shape
    rB, cB = B.shape
    if(cA!=rB):
        return -1
    C = np.zeros((rA, cB))
    for i in range(rA):
        for j in range(cB):
            tmp=0
            for k in range(rB):
                C[i,j]=C[i,j]+(A[i,k]*B[k,j])
    return C;

def mTranspose(A):
	rA, cA = A.shape
	B = np.zeros((cA,rA))
	for i in range(0,rA):
	    for j in range (0,cA):
	        B[j,i] = A[i,j]
	return B
print('A nhan B')
print(mMultiply(A,B))
print('A cong B')
print(mPlus(A,B))
print('A tru B')
print(mMinus(A,B))
print('B nhan A')
print(mMultiply(B,A))
print('B cong A')
print(mPlus(B,A))
print('B tru A')
print(mMinus(B,A))
print('A2 nhan B2')
print(mMultiply(A2,B2))
print('matran chuyen vi A2')
print(mTranspose(A2))