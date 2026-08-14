a=[1,2,3,4,5,6]
print(a)
a.append(True)
a.append("emc")
a.append(6)
print(a)
a.insert(0,10)
a[1]=11
print(a)
a.pop(5)
print(a)
print(type(a))


arr1=[1,2,3,4]
arr2=[10,20,30,40]
arr1.extend(arr2)
print(arr1)

array=(1,2,3,4)
print(type(array))
array2=list(array)
print(array2)
array2.pop()
print(array)
print(array2)

set1={1,2,3,4}
set1.add(10)
print(set1)
set1.remove(3)
print(set1)
set1.pop()
print(set1)


dictionary={
"name":"greenLynk",
"age":26,
"location":"Neyveli",
"users":["Raj","Mohan"]
    }
del dictionary["age"]
print(dictionary)
dictionary.clear()
print(dictionary)
