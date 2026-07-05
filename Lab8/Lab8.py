Andersen={"The Emperor’sNew Clothes", "The Little Mermaid", "The Little Match Girl", "The Snow Queen"}
Shakespeare = {"Romeo and Juliet", "Hamlet", "King Lear","Macbeth", "A Midsummer Night’s Dream", "A Comedy of Errors"}
Tragedy={"Medea", "Octavia", "Oedipus", "Ur-Hamlet","Romeo and Juliet", "Hamlet", "King Lear", "Macbeth"}
Comedy = {"The Three Musketeer", "The Clouds", "A Midsummer Night’s Dream", "A Comedy of Errors"}
Uncategory= {"Don Quixote", "Rapunzel", "Cinderella","The Emperor’s New Clothes", "The Little Mermaid", "The Little Match Girl", "The Snow Queen"}
Shakespeare_Tragedy = Shakespeare.difference(Tragedy)
Andersen_Comedy = Andersen.intersection(Comedy)
a=[Shakespeare_Tragedy,Andersen_Comedy]
b=[Andersen,Shakespeare,Tragedy,Comedy,Uncategory]
d=['Andersen','Shakespeare','Tragedy','Comedy','Uncategory']
c=['Shakespeare_Tragedy','Andersen_Comedy']
for i in range(len( a)):
	for j in range (len(b)):
		print(c[i] +"and"+d[j])
		print("Is subset ", a[i].issubset(b[j]))
		print("Is superset ", a[i].issuperset(b[j]))
		print("Is disjiont ", a[i].isdisjoint(b[j]))
Work=Tragedy.union(Comedy.union(Uncategory))
def checkAuthor(Name):
	a=set([Name]);
	if a.issubset(Andersen):
		return "Andersen"
	elif a.issubset(Shakespeare):
		return "Shakespeare"
	else:
		return "Unknown"
Author_Of = {}
for x in Work:
	Author_Of[x]=checkAuthor(x);
print(Author_Of['Hamlet'])
Unknown = Work.difference(Andersen).difference(Shakespeare)
Written_By={'Andersen': Andersen, 'Shakespeare': Shakespeare,'Unknown': Unknown }
print(Written_By['Andersen'])
print("\nSách được viết bởi Andersen: ")
print(Written_By["Andersen"])

def count(Name):
    a = set([Name])
    sum = 0
    list = [Andersen, Shakespeare, Tragedy, Comedy, Uncategory, Shakespeare_Tragedy, Andersen_Comedy, Work]
    for x in list:
        if a.issubset(x):
            sum += 1
    return sum

Work_Count = {}
for x in Work:
    Work_Count[x] = count(x)
print("\nSo luong set moi cuon sach xuat hien: ")   
print(Work_Count)
Num_Works = len(Work)
print("\nSố luong sach trong Lab: ",Num_Works)
tmp = []
Work_Sort = {}
max_Appear = 0
for i in Work_Count:
    if(max_Appear < Work_Count[i]):
        max_Appear = Work_Count[i]
while(max_Appear > 0):
    for j in Work_Count:
        if(max_Appear == Work_Count[j]):
            Work_Sort[j] = max_Appear
    max_Appear -= 1

print("\nDanh sach cac sach theo so lan xuat hien: ")
print(Work_Sort)