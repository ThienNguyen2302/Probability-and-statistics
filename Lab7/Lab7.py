#ex1
def theves(n):
	if(n==1):
		return 1
	return n+theves(n-1)
i=1
while theves(i)<40:
	i+=1
print(i)
def richer(a,b):
	if(a>b):
		return a;
	else:
		return b
def richest(a,n):
	if(n==1):
		return a[0]
	return richer(a[n-1],richest(a,n-1))
def waytochoose(n, k):
	if n==k or k==0:
		return 1
	return waytochoose(n - 1, k) + waytochoose(n - 1, k - 1)
def waytochooseP(n, k):
	if n==k or k==0:
		return 1
	return n * waytochooseP(n-1, k)
def characters(n):
	if n==1:
		return 1;
	return 2*characters(n-1)
i=50
u=0
while(waytochoose(50,u)<=1000):
	u+=1
print (u-1)
while(waytochooseP(50,i)<=10000):
	i-=1
print(i+1)
def Fibonacci(n):
	if(n<2):
		return 1
	return Fibonacci(n-1)+ Fibonacci(n-2)
def towerOfHanoi(n,A,B,C):
    if(n==1):
        print(A+'----->'+C)
        return 0;
    towerOfHanoi(n-1,A,C,B);
    towerOfHanoi(1,A,B,C);
    towerOfHanoi(n-1,B,A,C);
print(towerOfHanoi(3,'A','B','C'))