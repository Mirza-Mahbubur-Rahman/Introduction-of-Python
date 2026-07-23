my_list = ["case", "ball", "Toy", "Ruby", "apple"]
product_list = [("laptop", 2000), ("mouse", 75), ("keyboard", 110) ]
numb = [85, 25, 54, 37, 99, 10]

new_sorted = sorted(my_list) # normal sorting
new_sorted2 = sorted(my_list, key=str.lower) # the function (str.lower) in key parameter makes the sorting case insensitive
new_sorted3 = sorted(my_list, key=len) # key=len makes the sorting by length
combine_sorting = sorted(my_list, key=lambda x:(len(x), str.lower(x)))# It sorts the list by two criteria in order: First, by the length of the string (len(x)). Second, alphabetically ignoring case differences (str.lower(x))

print(new_sorted)# ['Ruby', 'Toy', 'apple', 'ball', 'case']
print(new_sorted2)# ['apple', 'ball', 'case', 'Ruby', 'Toy']
print(new_sorted3)# ['Toy', 'case', 'ball', 'Ruby', 'apple']
print(combine_sorting)# ['Toy', 'ball', 'case', 'Ruby', 'apple']

sorted_products = sorted(product_list) 
sorted_products2 = sorted(product_list, key=lambda x: x[1])# it tells to sort the list by the index 1 (x[1]) of each tuple

print(sorted_products)#[('keyboard', 110), ('laptop', 2000), ('mouse', 75)]
print(sorted_products2)# [('mouse', 75), ('keyboard', 110), ('laptop', 2000)]

numb.sort()# modify original list
print(numb)

#Reverse
print("Reverse list:")
reverse_sorted = new_sorted[::-1]
reverse_sorted2 = sorted(new_sorted2, reverse=True)
reverse_sorted3 = list(reversed(sorted_products2))

print(reverse_sorted)
print(reverse_sorted2)
print(reverse_sorted3)
