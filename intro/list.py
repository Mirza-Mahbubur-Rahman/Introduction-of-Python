# python list is closest equivalent to js array
fruits = ["mango", "apple", "banana"]
numb = [2,5,3,9,10]

print(fruits)
print(len(fruits))

# index as js
print(fruits[1])

#add to end
fruits.append("orange")
fruits.append("pineapple")
print(fruits)

#add to front
fruits.insert(0, "lichi")
print(fruits)

#remove from end
fruits.pop()
print(fruits)

#remove from front
fruits.pop(0)
print(fruits)

#add any where
fruits.insert(2, "Blue Berry")
print(fruits)

#remove from anywhere
fruits.pop(3)
print(fruits)

#index from end
print(fruits[-1])
print(fruits[-2])

print(len(fruits))

# js like map
doubled = map(lambda x: x * 2, numb )# in js numb.map((x)=> x * 2)
print(list(doubled))# list() is needed only to print the result. under the hood it works fine in a normal coding
print(list(doubled))# second time it will show blank array

# Comprehension

tripled = (x * 3 for x in numb) #Using parentheses actually creates a Generator, which is why it empties out after reading it once (just like the map example).

#To get a true, reusable Python list using comprehension, use square brackets []
tripled_list = [x * 3 for x in numb] 
print(list(tripled))
print(tripled_list)
