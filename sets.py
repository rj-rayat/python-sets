home = {"Rayat", "Rayat", "Hiti", "AMra"}
print(home)

thisset = {"apple", "banana", "cherry", True, 1, 2}

print(len(thisset))

thisset.add("orange")
print(thisset)
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)

thisset.remove("pineapple")
print(thisset)

thisset.discard("pin");
print(thisset)

thisset.pop()
print(thisset)

# thisset.clear()
# print(thisset)

for i in thisset:
    print(i)