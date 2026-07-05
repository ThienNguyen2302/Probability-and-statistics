S1='For all people, if they are blond then they are westerners'
print(S1)
print("D is 'people'")
print("P is 'is blond'")
print("Q is 'is westerners'")
print('Formal form: For all x in D, P(x) then Q(x)\n') 
S2='Exist a person, whose hair is black but is a westerner'
print(S2)
print("D is 'person'")
print("P is 'hair is black'")
print("Q is 'is a western'")
print('Formal form: Exist x in D such that P(x) and Q(x)\n')
S3='For all students, if they study correctly then they have high score'
print(S3)
print("D is 'students'")
print("P is 'study correctly'")
print("Q is 'have high score'")
print('Formal form: For all x in D, P(x) then Q(x)\n')
S4='For every mammal, if they live in the sea, they are either dolphins or whales'
print(S4)
print("D is 'mammal'")
print("P is 'live in the sea'")
print("Q is 'are either dolphins or whales'")
print('Formal form: For every x in D, P(x) then Q(x)\n')
S5='For every bird, if they don’t have wings and can swim then they are penguins'
print(S5)
print("D is 'bird'")
print("P is 'don't have wings and can swim'")
print("Q is 'are penguins'")
print('Formal form: For every x in D, P(x) then Q(x)\n')
S6='Exist a bird, who have wing but can’t fly'
print(S6)
print("D is 'bird'")
print("P is 'have wing'")
print("Q is 'can't fly'")
print('Formal form: Exist x in D such that P(x) and Q(x)')
def formalConvertPQ(S):
	D = 'D is'
	P = 'P '
	Q = 'Q '
	F = 'Formal form: '
	keys = ['For all', 'Exist', 'For every']
	temp = S.split(',')
	for item in keys:
		if item in temp[0]:
			D += temp[0][len(item):]
			F += item + ' x in D'
			key = item
			if item == keys[1]:
				F += ' such that P(x) and Q(x)'
				temp1 = temp[1].split('but')
				temp2 = temp1[0].split()
				P += " ".join(temp2[1:])
				Q += temp1[1]
			else:
				F += ', P(x) then Q(x)'
				if(len(temp) == 2):
					temp2 = temp[1].split('then')
					P += temp2[0][2:]
					Q += temp2[1][1:]
				else:
					temp3 = temp[1].split()
					temp4 = temp[2].split()
					P += " ".join(temp3[2:])
					Q += " ".join(temp4[1:])
			break
	return D,P,Q,F
d,p,q,f = formalConvertPQ(S1)
print(d)
print(p)
print(q)
print(f)