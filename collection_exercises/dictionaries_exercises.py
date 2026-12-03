# dictionary: ordered, changeable, no duplicate keys
mydict: dict[str, object] = {
    "name": "alreyan",
    "age": 30,
    "city": "New York"
}

print(type(mydict))
print(mydict)
print(mydict["name"])   # accessing the value of the key "name"
print(len(mydict))      # number of key-value pairs

new_dict: dict[str, object] = {
    "name": "ahmed",
    "age": 23,
    "city": "los angeles",
    "colors": ["red", "green", "blue"]
}
print(new_dict)
new_dict["age"] = 27 #changing the value of the key "age"
print(new_dict)
mydict["city"] = "kuwait" #change the value of the key "city"

mydict.update({"age": 35, "city": "New York"})
print(mydict)

mydict["country"] = "USA" #adding a new key-value pair
print(mydict)

mydict.pop("age") #removing a key-value pair
print(mydict)

del mydict["city"] #removing a key-value pair
print(mydict)

mydict.clear() #removing all key-value pairs
print(mydict)