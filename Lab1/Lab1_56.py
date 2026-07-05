a=input('nhap phep tinh: ');
s='';
b='';
c=[];
for i in a:
    if(i!='+' and i!='-' and i!='*' and i!='/'):
        s=s + i;
    else:
        c.append(int(s));
        s='';
        b=b+i;
c.append(int(s));
d={'+': c[0] + c[1] ,'-': c[0] - c[1] ,'*': c[0] * c[1] ,'/':c[0]/c[1]};
print(d[b]);
if (b=='+'):print(c[0]+c[1]);
elif (b=='-'):print(c[0]-c[1]);
elif (b=='*'):print(c[0]*c[1]);
elif (b=='/'):print(c[0]/c[1]);
