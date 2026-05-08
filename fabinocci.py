def fabinocci(n):
    if n==0:
        return 0
    elif n==1:
        return 2
    else : 
        return fabinocci(n-1) + fabinocci(n-2)
