list1=[1,2,3,4,5]
list1[0:2]=[6,7]
print(list1)
list1.append(9)
print(list1)
print(len(list1))
list1.insert(0,9)
print(list1)
list1.remove(4)# value
print(list1)
list1.pop(0)# index
print(list1)
list1.sort()
print(list1)
list1.sort(reverse=True)
print(list1)

tuble1=tuple(list1)
print(type(tuble1))

list2 = list(tuble1)
print(type(list2))

print(type(set(list1)))
set1=set(list1)
set2=set([1,2,3,4,5])
print(set1|set2)
print(set1.union(set2))

dict1={'a':1,'b':2,'c':3}   
print(dict1['a'])
dict1[1]='one'
print(dict1)
print(dict1.keys())
li=dict1.keys()
print(type(li))
print(list(li)[0])
print(dict1[list(li)[0]])
dict1.pop('a')