k=[67,89,90,78,34,32,45]
print(k)

def selectionSort(sc):
    n=len(sc)
    for i in range (n):
        min_index=i
        for j in range(i+1,n):
            if sc[j]<sc[min_index]:
                min_index=j
        sc[i],sc[min_index]=sc[min_index],sc[i]
    return sc
tk=selectionSort(k)
print(tk)

                    
       