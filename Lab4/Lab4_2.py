import random;
import math;
def check2a():
	for x in range(101):
		if (x**2)==(15**2+16**2):
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check2b():
	for x in range(101):
		if (x**2)==(12**2+16**2):
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check2c():
	for x in range(-50,51):
		if (x**2)>=99*x:
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check2d():
	for x in range(50,101):
		if x*(x+1)*(x+2)%6 != 0:
			return "the given statement is correct when x equal to " +format(x);
	return "the given statement is incorrect for all values x within the given domain."
def check2e():
	y=random.randint(0,100)
	for x in range(50,101):
		if math.sqrt(x+y)==math.sqrt(x)+math.sqrt(y):
			return "the given statement is correct when x equal to " +format(x) +" and y equal to " + format(y);
	return "the given statement is incorrect for all values x within the given domain."
print("2a) " + check2a());
print("2b) " + check2b());
print("2c) " + check2c());
print("2d) " + check2d());
print("2e) " + check2e());