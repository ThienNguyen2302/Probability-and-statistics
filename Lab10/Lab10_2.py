class bNode(object):
	def __init__(self,data=None):
		self.left = None
		self.right = None
		self.data = data
def LNR(A):
	if(A):
		LNR(A.left)
		print(A.data)
		LNR(A.right)
def NLR(A):
    if(A):
        print(A.data)
        LNR(A.left)
        LNR(A.right)
def LRN(A):
    if(A):
        LNR(A.left)
        LNR(A.right)
        print(A.data)
def depthFirstSearch(A,Data):
	found = False
	if A==None:
		return
	print(A.data, end=' ')
	if A.data==Data:
		print()
		return True
	if found!=True:
		found = depthFirstSearch(A.left, Data)
	if found!=True:
		found = depthFirstSearch(A.right, Data)
	return found
#def breadthFirstSearchV(A,Data):
    #found = False
	#if A==None:
		#return
        
A=bNode(2)
A.left=bNode(7)
A.right=bNode(5)
B=A.left
C=A.right
B.left=bNode(2)
B.right=bNode(6)
C.right=bNode(9)
D=B.right
E=C.right
D.left=bNode(5)
D.right=bNode(11)
E.left=bNode(4)
F=D.left
G=D.right
H=E.left

a=bNode(50)
a.left=bNode(17)
a.right=bNode(76)
a1=a.left
a2=a.right
a1.left=bNode(9)
a1.right=bNode(23)
a2.left=bNode(54)
a3=a1.left
a4=a1.right
a5=a2.left
a3.right=bNode(14)
a4.left=bNode(19)
a5.right=bNode(72)
a6=a3.right
a7=a4.left
a8=a5.right
a6.left=bNode(12)
a8.left=bNode(67)
a9=a6.left
a10=a8.left
DFS(a,14)