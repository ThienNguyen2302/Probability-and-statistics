def checkPrime(n):
	for i in range(2,n):
		if((n%i)==0):
			return False
	return True
def nextPrime(n):
	n=n+1
	while(not checkPrime(n)):
		n=n+1
	return n
def primeFact(n):
	x=2
	b=[]
	while(n>1):
		if(n%x==0):
			b.append(x)
			n=n/x
		else:
			x=x+1
	return b
def printPrime(n):
	b=[]
	for i in range (2,n):
		if(checkPrime(i)):
			b.append(i)
	return b
def printPrime2(n):
    O=[]
    if(n<2):
        return O
    O=[2]
    i=3
    j=0
    while(i<n):
        flag=True
        if(i%O[j]==0):
            flag=False
            i+=2
            j=0
        else:
            if(j+1<len(O)):
                j+=1
            else:
                if(flag):
                    O.append(i)
                i+=2
                j=0
    return O
def	gcd(a,b):
	while(b>0):
		tmp=b
		b=a%b
		a=tmp
	return a
def lcm(a,b):
	return (a*b)/gcd(a,b)
def D2B(n):
	if(n==1): return 1
	return n%2 + 10*(D2B(n//2))
def D2Bfrac(n):
	a=n//1
	b=n-a
	c=10
	d=0
	while(b!=1):
		b=b*2
		x=b//1
		d+=x/c
		c=c*10
	return D2B(a)+ d
def D2H(n):
    a={10:'A', 11:'B',12:'C',13:'D',14:'E',15:'F'}
    b=''
    while(n>0):
        x=n%16
        n=n//16
        if(x<10):
            b=str(x)+b
        else:
            x=int(x)
            b=a[x]+b
    return b
def convert2D(a,base1):
    n=len(a)
    convert=0
    mul=1
    d={'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'A':10,'B':11,'C':12,'D':13,'E':14,'D':15}
    for i in range(n):
        if(base1==2):
            convert=convert+(a[n-i-1]*mul)
            mul=mul*base1
        if(base1==16):
            x=d[a[n-i-1]]
            convert=convert+(x*mul)
            mul=mul*base1
    return convert
def convert2B(a,base1):
    n=len(a)
    convert=0
    mul=1
    tmp=0
    if(base1==10):
        for i in range(n):
            tmp=tmp+(a[n-i-1]*mul)
            mul=mul*10
    if(base1==16):
        tmp=convert2D(a,base1)
    convert=D2B(tmp)
    return convert
def convert2H(a,base1):
    c={10:'A', 11:'B',12:'C',13:'D',14:'E',15:'F'}
    tmp=0
    mul=1
    if(base1==10):
        n=len(a)
        for i in range(n):
            tmp=tmp+(a[n-i-1]*mul)
            mul=mul*10
    if(base1==2):
        tmp=convert2D(a,base1)
    convert=D2H(tmp)
    print(tmp)
    return convert
def convert(a,base1,base2):
    #HTD, BTD
    if(base2==10):
        return convert2D(a,base1)
    if(base2==2):
        return convert2B(a,base1)
    if(base2==16):
        return convert2H(a,base1)
#a=[1,1,0]
print(D2H(1110))
print(convert([1,1,1,1,0],2,10))