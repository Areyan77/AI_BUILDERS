mylist = [1, 2, 3, 4, 5]
print (type(mylist))
print(mylist[0]) #accessing the first element of the list
print(len(mylist)) #length of the list 
#add items to the list 
mylist .append(10)
print(mylist)
fruit_list = ["apple", "banana", "cherry","kiwi"]
fruit_list.append("orange")
print(fruit_list)
#remove item from the list
mylist.remove(4)
print(mylist)
#remove at a specific index
del mylist[3]
print(mylist)
mylist.pop(2)
print(mylist)
mylist.clear()
print(mylist)
mylist.extend(len(fruit) for fruit in fruit_list)
print(mylist)
#list comprehension
new_list: list[str] = []
for x in fruit_list:
    if "a" in x:
        new_list.append(x)
        print(new_list)
        range_list = [x for x in fruit_list if "a" in x]
        print(range_list)
        range_list2 = [x for x in range (10) if x % 2 == 0]
        print(range_list2)



