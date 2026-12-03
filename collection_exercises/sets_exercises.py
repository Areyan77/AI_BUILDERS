# sets: unchangeable, unordered no duplicate values
myset: set[int | str] = {1, 2, 3, 4, 5}
print(type(myset))
print(myset)
print(len(myset))
#remove item from the set 
myset.remove(3)
print(myset)
# add new item to the set 
myset.add(10)
print(myset)
fruit_set = {"apple", "banana", "cherry"}
myset.update(fruit_set)
print(myset)
myset.remove(2)
print(myset)
#discard item from the set 
myset.discard("banana")
print(myset)
#pop item from the set 
myset.pop()
print(myset)
myset.clear()
print(myset)

