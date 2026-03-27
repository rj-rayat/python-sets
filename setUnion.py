thisset = {"apple", "banana", "cherry", True, 1, 2};
tropical = {"pineapple", "mango", "papaya"};
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

newSet = thisset.union(tropical)
print(newSet)

newSet2 = thisset | tropical
print(newSet2)

newSet3 = thisset.union(tropical, set1, set2, set3, set4)
print(newSet3)