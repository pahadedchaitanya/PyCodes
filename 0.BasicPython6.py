fruitsl1 = ['Apple','Berry','Cherry','Papaya']
fruitsl2 = fruitsl1
fruitsl3 = fruitsl1[:]
fruitsl2[0] = "Guava"
fruitsl3[1] = 'Kiwi'

sum = 0
for ls in (fruitsl1,fruitsl2,fruitsl3):
     if ls[0] =='Guava':
          sum+=1
     if ls[1] == "Kiwi":
          sum+=20
print(sum)

print()

def f(i, values =[]):
    values.append(i)
    print (values)
f(1)
f(2)
f(3)

print()

def func(value, values):
    var=1
    values[0] =44
t =3
v=[1,2,3]
func(t,v)
print(t,v[0])

print()

dict = {'c':97, 'a':96, 'b':98}
for _ in sorted(dict):
    print(dict[_])

print()

fruits = {}
def addone(index):
    if index in fruits:
        fruits[index] += 1
    else:
        fruits[index] = 1

addone("Apple")
addone("Banana")
addone('apple')
print(len(fruits))
