from functools  import reduce
str1 ="rakesh"
str2 ="sivaratri"
result = reduce(lambda x,y : x+y, [str1," ", str2])
print(result)

