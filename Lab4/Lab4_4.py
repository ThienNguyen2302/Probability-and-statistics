def check4a():
    sum1=0
    sum2=0
    for x in range(11):
        for y in range(11):
            sum1+=(x+y)**2
            sum2+=(x+2*y)**2

    return (sum1>sum2)
def factorial(x):
    if(x==1 or x==0):
        return 1
    return x*factorial(x-1)
def check4b():
    m=factorial(20)
    sumx=0;
    for x in range (11):
        sumx+= factorial(x)
    return m<sumx
def check4c():
    sumx=0
    for x in range (11):
        sumx+=3*(x**2)
    return sumx>=(10**3)
def check4d():
    sum1=0
    for x in range (5,11,1):
        sum1+=4*(x**3)+6*(x**2)+2*x-1
    return sum1> 10**4+2*(10**3)+10**2-5**4-2*(5**3)-(5**2)
print("4a: " + format(check4a()))
print("4b: " + format(check4b()))
print("4c: " + format(check4c()))
print("4d: " +format(check4d()))