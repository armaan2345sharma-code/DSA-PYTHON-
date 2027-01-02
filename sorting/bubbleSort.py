k=[45,89,90,78,67,56,34,23,12]
print(k)
def bubbleSort(bc):
    n=len(bc)
    for i in range(n):
        for j in range(0,n-i-1):
            if bc[j]>bc[j+1]:
                bc[j],bc[j+1]=bc[j+1],bc[j]
            
    return bc
    

t=bubbleSort(k)
print(t)