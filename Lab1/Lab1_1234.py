print(15*2+7*8);
print(20-15+15*2);
print(20-30-3*15+5*5**2);
print((4/6+2/6)/(5/2+1/2));
print(14/2+7);
print(5*2/(5-20*3**2+30));
print('15*2+7*8 = ',15*2+7*8);
print('20-15+15*2 = ',20-15+15*2);
print('20-30-3*15+5*5**2 = ',20-30-3*15+5*5**2);
print('(4/6+2/6)/(5/2+1/2) = ',(4/6+2/6)/(5/2+1/2));
print('14/2+7 = ',14/2+7);
print('5*2/(5-20*3**2+30) = ',5*2/(5-20*3**2+30));
def sumN(n):
    sum=0
    if(n>0):
        for i in range(n+1):
            sum=sum+i;
    elif (n<0):
        for i in range(-n+1):
            sum=sum-i;
    return sum;
A=input("input your string: ");
B=A.split(" ");
C="".join(B)
D="_".join(B);
print(C);
print(D);
    
