def mSum(A,B):
    if (len(A)==len(B)and len(A[0])==len(B[0])):
        C=[];
        for i in range(len(A)):
            tmp=[];
            for j in range(len(A[0])):
                tmp.append(A[i][j]+B[i][j]);
            C.append(tmp);
        print('tong A,B: ')
        print(C);
    else: print('matrix dimension error');
def mProd(A,B):
    if len(A[0])==len(B):
        C=[];
        for i in range(len(A)):
            tmp=[];
            for j in range(len(B[0])):
                value=0;
                for k in range(len(A[0])):
                    value=value+A[i][k]*B[k][j];
                tmp.append(value);
            C.append(tmp);
        print('tich A,B');
        print(C);
    else: print('matrix dimension error');
print('nhap kich thuoc ma tran A: ')
a=int(input('nhap so dong: '))
b=int(input('nhap so cot: '))
A=[]
for i  in range(a):
    list=[]
    for j in range(b):
        list.append(int(input('nhap phan tu: ')))
    A.append(list);
mSum(A,A)
mProd(A,A)