def sum(A,B):
    if(len(A)>len(B)):
        for i in range ((len(A)-len(B))):
            B='0'+B
    elif(len(B)>len(A)):
        for j in range ((len(B)-len(A))):
            A= '0' +A
    C=''
    tmp=0
    for i in range(len(A)-1,-1,-1):
        if(tmp==0):
            if(A[i]=='1' and B[i]=='1'):
                C='0'+ C
                tmp=1
            elif(A[i]=='0' and B[i]=='0'):
                C='0'+C
            else:
                C='1'+C
        else:
            if(A[i]=='0' and B[i]=='0'):
                C='1'+C
                tmp=0
            elif(A[i]=='1' and B[i]=='1'):
                C='1'+C
            else:
                C='0'+C
    if(tmp == 1):
        C='1'+C
    return C

def dif(A,B):
    if(len(A)>len(B)):
        for i in range ((len(A)-len(B))):
            B='0'+B
    elif(len(B)>len(A)):
        for j in range ((len(B)-len(A))):
            A= '0' +A
    C=''
    tmp=0
    for i in range(len(A)-1,-1,-1):
        if tmp == 0 :
            if A[i] == "1":
                if B[i] == '1':
                    C='0'+ C
                else:
                    C='1'+ C
            else:
                if B[i] == '0':
                    C='0'+C
                else:
                    C='1'+C
                    tmp=1
        else:
            if A[i] == "1":
                if B[i] == '1':
                    C='1'+ C
                else :
                    C='0'+C
                    tmp=0
            else:
                if B[i] == '1':
                    C='0'+C
                else:
                    C='1'+C
    if(tmp==1):
        return 'error';
    while(C[0] != '1'):
        C=C[1::]
        if(len(C) == 1 and C[0] == '0'):
            return '0'
    return C;

def prod(A,B):
    C=''
    for i in range(len(B)-1,-1,-1):
        D=''
        if(B[i] == "1"):
            D=A
            for j in range (len(B)-i -1):
                D=D+'0'
        C=sum(C,D)
    return C;

def bitwiseAnd(A,B):
    if(len(A)>len(B)):
        for i in range ((len(A)-len(B))):
            B='0'+B
    elif(len(B)>len(A)):
        for j in range ((len(B)-len(A))):
            A= '0' +A
    C=''
    for i in range(len(A)-1,-1,-1):
        if(A[i] == '1' and B[i] == '1'):
            C='1'+C
        else:
            C='0' +C
    while(C[0] != '1'):
        C=C[1::]
        if(len(C) == 1 and C[0] == '0'):
            return '0'
    return C

def bitwiseOr(A,B):
    if(len(A)>len(B)):
        for i in range ((len(A)-len(B))):
            B='0'+B
    elif(len(B)>len(A)):
        for j in range ((len(B)-len(A))):
            A= '0' +A
    C=''
    for i in range(len(A)-1,-1,-1):
        if(A[i] == '0' and B[i] == '0'):
            C='0'+C
        else:
            C='1'+C
    while(C[0] != '1'):
        C=C[1::]
        if(len(C) == 1 and C[0] == '0'):
            return '0'
    return C

def bitwiseXor(A,B):
    if(len(A)>len(B)):
        for i in range ((len(A)-len(B))):
            B='0'+B
    elif(len(B)>len(A)):
        for j in range ((len(B)-len(A))):
            A= '0' +A
    C=''
    for i in range(len(A)-1,-1,-1):
        if(A[i] == B[i]):
            C='0'+C
        else:
            C='1'+C
    while(C[0] != '1'):
        C=C[1::]
        if(len(C) == 1 and C[0] == '0'):
            return '0'
    return C

def bitwiseNot(A):
    C=''
    for i in range(len(A)-1,-1,-1):
        if(A[i] == '1'):
            C='0'+C
        else:
            C='1'+C
    while(C[0] != '1'):
        C=C[1::]
        if(len(C) == 1 and C[0] == '0'):
            return '0'
    return C

def bitwiseLeftShift(A):
    A=A+A[0]
    A=A[1::]
    while(A[0] != '1'):
        A=A[1::]
        if(len(A) == 1 and A[0] == '0'):
            return '0'
    return A

def bitwiseRightShift(A):
    A=A[-1] + A
    A=A[0:len(A)-1]
    while(A[0] != '1'):
        A=A[1::]
        if(len(A) == 1 and A[0] == '0'):
            return '0'
    return A

def bin2Hex(A):
    while (len(A) % 4 !=0):
        A='0' + A
    B={'0000':'0','0001':'1','0010':'2','0011':'3','0100':'4','0101':'5','0110':'6','0111':'7','1000':'8','1001':'9','1010':'A','1011':'B','1100':'C','1101':'D','1110':'E','1111':'F'}
    C=''
    for i in range (0,len(A),4):
        D=A[i:(i+4)]
        C=C+B[D]
    return C