import random as random
#2
#a
def s(a,b):
	tmp1 = 0
	tmp2 = 0
	count = 0
	for i in range(len(a)):
		if(a[len(a)-i-1] == 1):
			tmp1 += 2**i
	for i in range(len(b)):
		if(b[len(b)-i-1] == 1):
			tmp2 += 2**i
	tmp = tmp1 + tmp2
	result = []
	while(tmp > 1):
		result.append(tmp%2)
		tmp = tmp//2
	result.append(tmp)
	result = result[::-1]
	return result
		
def p(a,b):
	tmp1 = 0
	tmp2 = 0
	count = 0
	for i in range(len(a)):
		if(a[len(a)-i-1] == 1):
			tmp1 += 2**i
	for i in range(len(b)):
		if(b[len(b)-i-1] == 1):
			tmp2 += 2**i
	tmp = tmp1 * tmp2
	result = []
	while(tmp > 1):
		result.append(tmp%2)
		tmp = tmp//2
	result.append(tmp)
	result = result[::-1]
	return result
	
def d(a,b):
	tmp1 = 0
	tmp2 = 0
	count = 0
	for i in range(len(a)):
		if(a[len(a)-i-1] == 1):
			tmp1 += 2**i
	for i in range(len(b)):
		if(b[len(b)-i-1] == 1):
			tmp2 += 2**i
	tmp = tmp1 - tmp2
	if(tmp < 0):
		return None
	else:
		result = []
		while(tmp > 1):
			result.append(tmp%2)
			tmp = tmp//2
		result.append(tmp)
		result = result[::-1]
		return result

Cal={"+":s,"-":d,"*":p}
#b
print("2b)")
A=[1,0,1,0,1,1,1,1]
B=[1,1,0,0,1,1,0,0]
print(Cal['+'](A,B))
print(Cal['-'](A,B))
print(Cal['*'](A,B))
#c
def calList(a,b):
	print("Sum: ",s(a,b))
	print("Difference: ",d(a,b))
	print("Product: ",p(a,b))
#d
print("2d)")
def randomCalList():
	a=[]
	b=[]
	for i in range(0,random.randint(1,10)):
		n=random.randint(0,1)
		a.append(n)
	print("a=",a)
	for i in range(0,random.randint(1,10)):
		n=random.randint(0,1)
		b.append(n)
	print("b=",b)
	calList(a,b)
randomCalList()
print("2e)")
def inputCalList():
	a=[]
	b=[]
	n=int(input("So luong bit cua so nhi phan a "))
	for i in range(0,n):
		tmp=int(input("Nhap bit thu "+str(i+1)+ ": "))
		a.append(tmp)
	n=int(input("So luong bit cua so nhi phan b "))
	for i in range(0,n):
		tmp=int(input("Nhap bit thu "+str(i+1)+": "))
		b.append(tmp)	
	calList(a,b)
inputCalList()