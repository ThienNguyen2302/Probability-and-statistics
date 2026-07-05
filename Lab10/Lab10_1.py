T1=[2,7,5,2,6,None,9,None,None,5,11,None,None,4,None]
T2=[50,
17,76,
9,23,54,None,
None,14,19,None,None,72,None,None,
None,None,12,None,None,None,None,None,None,None,67,None,None,None,None,None]
def printT(T):
	i=1
	print(T[0])
	while(2**i <= len(T)-1):
		for j in range (0,2**i,2):
			print(T[(2**i)+j-1],T[(2**i)+j])
		i+=1
printT(T2)