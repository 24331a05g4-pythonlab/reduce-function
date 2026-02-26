from functools import reduce
numbers = list(map(int, input("Enter list of numbers : ").split()))
maximum = reduce(lambda x, y: x if x > y else y, numbers)
print("Maximum number:", maximum)