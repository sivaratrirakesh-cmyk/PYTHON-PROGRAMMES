from functools import reduce
num = [1, 2, 3, 4, 5, 6, 0]
R = reduce(lambda x,y : x if x<y else y, num)
print(R)