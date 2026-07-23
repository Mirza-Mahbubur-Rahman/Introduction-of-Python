x = "Hello World 🤩"
a = 10
b = 50
c = a * b

encoded = x.encode("utf-8")
print(encoded)
print(type(encoded))
print(x.split()[1])
#Center Method
centered = x.center(100)
print(centered)
#replace method
replaced = x.replace("World", "Bangladesh")
print(replaced)
# format method
print(f"I have {c + b} tk")
# Or
print("I have {} tk".format(c + a))