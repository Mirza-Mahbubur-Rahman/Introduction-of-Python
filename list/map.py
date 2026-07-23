#Python comprehension is closest equivalent to js map

numb = [2,5,3,9,10]
fruits = ["mango", "apple", "banana"]

# MAP
#Only recommended if working with massive datasets and want to leverage its lazy evaluation to save memory
doubled = map(lambda x: x * 2, numb )# in js numb.map((x)=> x * 2)
print(list(doubled))# list() is needed only to print the result. under the hood it works fine in a normal coding
print(list(doubled))# second time it will show an6 empty list

# Comprehension
# Recommended
tripled = (x * 3 for x in numb) #Using parentheses actually creates a Generator, which is why it empties out after reading it once (just like the map example).
print(list(tripled))

#To get a true, reusable Python list using comprehension, use square brackets []
logical_list = [x for x in numb if x > 2]
print(logical_list)

odd_list = [o for o in numb if o % 2 == 1 ]
print(odd_list)

boolean_list = [x > 2 for x in numb] # returns boolean result
print(boolean_list)


#other practical difference
n_list = [f for f in fruits if "n" in f]
print(n_list) # Result: ["mango", "banana"]

e_list = map(lambda f: f if "e" in f else None, fruits )
print(list(e_list)) # Result: [None, 'apple', None] instead of ['apple'] only