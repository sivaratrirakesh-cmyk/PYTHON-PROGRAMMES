try:
    marks = 25
    result = 25/0
    print(result)
except ZeroDivisionError:
    print("a number cannot be divide by zero")
finally:
    print("code runs successfully")