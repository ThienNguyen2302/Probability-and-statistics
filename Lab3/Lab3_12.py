S1="For all fishes, they need water to survive";
print(S1)
print("D is 'fishes'")
print("P is 'need water to survive'")
print('Formal form: For all x in D, P(x) \n')
S2="Exist a person, who is left handed";
print(S2)
print("D is 'person'")
print("P is 'is left handed'")
print('Formal form: Exist a x in D such that P(x)')
S3="Exist an employee in the company, who is late to work everyday"
print(S3)
print("D is 'employee in the company'")
print("P is 'is late to work everyday'")
print('Formal form: Exist a x in D such that P(x)\n')
S4='For all fishes in this pond, they are Koi fish'
print(S4)
print("D is 'fishes in this pond'")
print("P is 'are Koi fish'")
print('Formal form: For all x in D, P(x)')
S5='There is at least one creature in the ocean, it can live on land'
print(S5)
print("D is 'creature in the ocean'")
print("P is 'can live on land'")
print('Formal form: Exist a x in D such that P(x)')
S6='Every students in class A did not pass the test'
print(S6)
print("D is 'students in class A'")
print("P is 'did not pass the test'")
print('Formal form: For all x in D, P(x)')  
def formalConvert(S):
	D = 'D is'
	P = 'P is '
	F = 'Formal form: '
	temp = S.split(',')
	keys = ['For all', 'Exist', 'There is at least one']
	for item in keys:
		if item in temp[0]:
			D += temp[0][len(item):]
			F += item
			if item == keys[0]:
				F += ' x in D, P(x)'  
			else:
				F += ' x in D such that P(x)'
			break
	temp1 = temp[-1].split()
	P += " ".join(temp1[1:])
	return D, P, F
p,d,f = formalConvert(S2)
print(p)
print(d)
print(f)