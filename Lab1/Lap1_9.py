def ithCombine(p,q):
    print('if',p,'then',q)
def panqCombine(p,q):
    a=q.split(' ');
    c=a[0]+' '+'not';
    i=1
    while(a[i]!=a[-1]):
        c=c+' '+a[i]
        i=i+1
    c=c+' '+a[-1]
    print(p,'and',c)
def npoqCombine(p,q):
    a=p.split(' ');
    c=a[0]+' '+'not';
    i=1
    while(a[i]!=a[-1]):
        c=c+' '+a[i]
        i=i+1
    c=c+' '+a[-1]
    print(c+', or',q)
ithCombine('it sunny','i go camping')
panqCombine('it sunny','i go camping')
npoqCombine('it sunny','i go camping')