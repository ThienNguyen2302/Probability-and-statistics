import math;
def notPrime(n):
	count=0;
	for i in range(2,n-1):
		if(n%i==0):
			return True
	return False
def check3a():
	print("there is an integer x such that 0<=x<=100 and x^3 <x")
	for x in range(101):
		if (x**3)<x:
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check3b():
	print("there is an integer x such that 0<=x<=100 and x is even and x*3+1 is not a prime number")
	for x in range(101):
		if x%2==0 and notPrime(x*3+1) :
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check3c():
	print("there is an integer x such that 0<=x<=100 and x is even and x*3+1 is not a prime number")
	for x in range(101):
		if x%2==0 and notPrime(x*5+3) :
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check3d():
	print('there is an integer c such that 0<=c<=100 and c%4==0 and for all integer a,b, c^2!=a^2+b^2')
	for c in range(101):
		check = True
		if(c%4 == 0):
			for a in range(101):
				for b in range(101):
					if(c**2 == a**2 + b**2):
						check = False
	if(check):
		return "The given statement is correct when c equal to " + format(c)
	return "The given statement is incorrect for all values c within the given domain"
	
print(check3a())
print(check3b())
print(check3c())
print(check3d())