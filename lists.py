mylist = ["apple", "banana", "cherry"]
print(mylist)

melist = ["apple", "banana", "cherry", "apple", "cherry"]
print(melist)

print(len(melist))

list1 = ["apple", "banana", "cherry"]
list2 = [1, 2, 5, 7, 9]
list3 = [True, False, False]
print(list2)

list4 = ["abc", 34, True, 40, "male"]
print(list4)

print(type(melist))

thislist = list(("apple", "banana", "cherry")) #note the double round brackets
print(thislist)

milist = ["ya", "ye", "yi"]
print(milist[2])

list5 = ["a", "b", "c", "d", "e"]
print(list5[2:4])
print(list5[:4])
print(list5[2:])

list5[2] = "z"
print(list5)

list5[2:4] = ["f", "t"]
print(list5)

melist.insert(2, "watermelon")
print(melist)

melist.append("orange")
print(melist)

tropical = ("mango", "guava", "papaya")
melist.extend(tropical)
print(melist)

thistuple = ("kiwi", "grape")
melist.extend(thistuple)
print(melist)

melist.remove("apple")
print(melist)

melist.pop(2)
print(melist)

melist.pop()
print(melist)

del melist[0]
print(melist)

melist.clear()
print(melist)

