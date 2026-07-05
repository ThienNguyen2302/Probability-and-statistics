#cau1
def goToRoma(A):
	
	C=""
	if(A<1 or A>3000):
		return "Number out of range";
	while(A-1000>=0):
		A=A-1000;
		C=C+"M";
	if( A== 999):
		C=C+"IM";
		A=A-999;
	while(A-500>=0):
		A=A-500;
		C=C+'D';
	if( A== 499):
		C=C+"IC";
		A=A-499;
	while(A-100>=0):
		A=A-100;
		C=C+'C';
	if( A== 99):
		C=C+"IC";
		A=A-99;
	while(A-50>=0):
		A=A-50;
		C=C+'L';
	if( A== 49):
		C=C+"IL";
		A=A-49;
	while(A-10>=0):
		A=A-10;
		C=C+'X';
	if( A== 9):
		C=C+"IX";
		A=A-9;
	while(A-5>=0):
		A=A-5;
		C=C+'V';
	if( A == 4):
		C=C+"IV";
		A=A-4;
	while(A-1>=0):
		A=A-1;
		C=C+'I';
	return C;
def returnFromRoma(R):
	B={'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1};
	i=0;
	C=0;
	while(i<len(R)):
		if(R[i] == "I" and R[i+1] != "I"):
			C=C+(B[R[i+1]]-B[R[i]])
			i=i+2
		else:
			C+=B[R[i]]
			i=i+1
	return C;
#cau3
def tconList(A,B):
    C=[0]*len(A)
    for i in range(0,len(A)):
        C[i]=A[i]
    for i in range(0,len(B)):
        C[i]+=(B[i], )
    return C
def lconList(A,B):
    C=[0]*len(A)
    for i in range(0,len(A)):
        C[i]=A[i]
    for i in range(0,len(B)):
        C[i].append(B[i])
    return C

#cau4
def dateCount(seconds):
	C= []
	A=seconds//31536000
	seconds=seconds%31536000
	C.append(A)
	A=seconds//86400
	seconds=seconds%86400
	C.append(A)
	A=seconds//3600
	seconds=seconds%3600
	C.append(A)
	A=seconds//60
	seconds=seconds%60
	C.append(A)
	C.append(seconds)
	return C;

def printDate(C):
	listdate=dateCount(C);
	B={0:' years, ', 1:' days, ', 2:" hours, ", 3:' minutes, ', 4: ' seconds.' }
	D={0:' year, ', 1:' day, ', 2:" hour, ", 3:' minute, ', 4: ' second.' }
	A=""
	for i in range (len(listdate)):
		if(listdate[i] != 0 ):
			if(listdate[i] == 1 ):
				A=A+str(listdate[i])+D[i]
			else:
				A=A+str(listdate[i]) + B[i]
	return A;