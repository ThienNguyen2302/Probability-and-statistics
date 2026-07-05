A1 = ["(A,C,5)","(A,D,3)","(B,C,3)","(B,D,2)","(C,D,1)","(C,E,3)","(D,E,1)","(D,F,3)","(E,F,4)"]
A2 = ["(A,C,2)","(A,D,3)","(A,E,3)","(B,C,3)","(B,D,2)","(C,D,2)","(C,E,8)","(C,F,6)","(D,F,5)","(E,F,3)"]

print("A1:")
for i in range(len(A1)):
	print(*A1[i])
		
print("\nA2:")
for i in range(len(A2)):
	print(*A2[i])