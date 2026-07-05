def nega(S):
    temp = S.split(',')
    item="For all"
    if item in temp[0]:
        A="We can find a " + temp[0][len(item):] + ", "
        b=temp[1].split(" ")
        if (len(b) == 5 ): 
            b.insert(3,'not');
            A=A+" ".join(b)
        else:
            b.insert(2,'not');
            A=A+ " ".join(b)
    else:
        if 'Exist' in temp[0]:
            a=temp[0].split(' ');
            A="For all " + ' '.join(a[2:]) +"," ;
        else:
            a=temp[0].split(' ');
            A="For all " +  ' '.join(a[5:])+","
        b=temp[1].split(" ")
        b.insert(3,'not');
        A=A+" ".join(b)
    return A;
S1="For all fishes, they need water to survive";
S4='For all fishes in this pond, they are Koi fish'
S2="Exist a person, who is left handed";
S3="Exist an employee in the company, who is late to work everyday"
S5='There is at least one creature in the ocean, it can live on land'
print(nega(S5))