a={1,2,3}
b={3,4,5}
print(a|b) #union
print(a&b) #intersection
print(a-b) #different
print(a^b) #sysmetric difference

squares={n**2 for n in range(5)}# set comprehension
print(squares)

student = {
    "ID": 1,
    "name": "Senghong",
    "age": "20",
    "score":[90,85]
}
print(student["name"])
#....................................
prices = {"apple":0.5, "banana": 0.3} #dictionary
for fruit, price in prices.items(): #run loop,take item in price to run
    print(fruit,"->",price)

doubled = {k: v*2 for k, v in prices.items()}
print(doubled)    