def fractional_knapsack():
    print("Enter The Weights")
    weights=list(map(int,input().split()))
    print("Enter The Values")
    values=list(map(int,input().split()))
    capacity=int(input("Enter the Capacity"))
    res=0
   
    for pair in sorted(zip(weights,values),key=lambda x : x[1]/x[0],reverse=True):
        if capacity < 0:
            break
        if pair[0] > capacity:
            res += int(capacity *(pair[1]/pair[0]))
        elif pair[0] < capacity:
            res +=pair[1]
            capacity-=pair[0]
        
    
    print(res)

fractional_knapsack()




