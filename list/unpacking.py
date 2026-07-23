#

fruits = ["mango", "apple", "banana", "orange"]
[good, better, *best] = fruits

print(best) #Python's version of the Rest operator { in js it's (...) } is the asterisk (*)
print(good) #"mango"
print(better) #"apple"

